"""Audit the CMU sleep and GPA dataset.

Run from anywhere:  python3 code/audit_script.py
Needs pandas. Reads the CSVs in ../data and never changes them.

Part 1 audits all 634 records. Part 2 checks my earlier 75-record sample and
compares it with the full dataset. Every heading says which dataset it uses.
"""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
NUMERIC = [
    "bedtime_mssd", "TotalSleepTime", "midpoint_sleep", "frac_nights_with_data",
    "daytime_sleep", "cum_gpa", "term_gpa", "term_units", "Zterm_units_ZofZ",
]
# Nights in each study's tracking window. These are inferred from the
# fractions in frac_nights_with_data (their denominators), not documented.
WINDOW_NIGHTS = {1: 29, 2: 28, 3: 28, 4: 30, 5: 29}


def load_clean(filename):
    """Load a CSV and turn blank or whitespace-only cells into missing values.

    The CMU file stores missing values as a single space, which pandas reads
    as text rather than missing. This only changes the copy in memory.
    """
    data = pd.read_csv(DATA / filename)
    data = data.replace(r"^\s*$", pd.NA, regex=True)
    for column in NUMERIC:
        if column in data:
            data[column] = pd.to_numeric(data[column])
    return data


# My audit categories. The 50% and 80% cutoffs are my choice, not CMU's.
def categorize_coverage(fraction, high=0.80, low=0.50):
    if fraction >= high:
        return "high (>= 80%)"
    elif fraction >= low:
        return "moderate (50%-<80%)"
    else:
        return "low (<50%)"


COVERAGE_ORDER = ["high (>= 80%)", "moderate (50%-<80%)", "low (<50%)"]


def heading(text):
    print("\n" + "=" * 70)
    print(text)
    print("=" * 70)


def show(table):
    print(table.to_string())


original = load_clean("cmu-sleep.csv")
sample = load_clean("cmu_sleep_audit_75.csv")
original_columns = [column for column in original.columns]

raw = pd.read_csv(DATA / "cmu-sleep.csv", dtype=str, keep_default_na=False)
full = original.copy()
full["sleep_hours"] = full["TotalSleepTime"] / 60
full["coverage"] = full["frac_nights_with_data"].apply(categorize_coverage)
full["nights_recorded"] = (
    full["frac_nights_with_data"] * full["study"].map(WINDOW_NIGHTS)
).round().astype(int)

# ---------------------------------------------------------------------------
heading("FULL DATASET (all 634 records): size and studies")
print("Records:", len(full))
show(full.groupby(["study", "cohort"]).size().rename("records"))

# ---------------------------------------------------------------------------
heading("FULL DATASET: missing values")
blank_cells = (raw[original_columns].apply(lambda s: s.str.strip() == "")).sum()
print("Missing values pandas finds without cleaning:",
      int(pd.read_csv(DATA / "cmu-sleep.csv").isna().sum().sum()))
print("Blank or whitespace-only cells:", int(blank_cells.sum()))
missing = full[original_columns].isna()
missing_columns = missing.sum()[lambda s: s > 0].index.tolist()
print("\nMissing values by column after cleaning:")
show(missing.sum()[missing_columns])
print("Records with at least one missing value:", int(missing.any(axis=1).sum()))
print("\nMissing values by study:")
show(missing[missing_columns].groupby(full["study"]).sum())

# ---------------------------------------------------------------------------
heading("FULL DATASET: checks against the documentation")
shared = full.groupby("subject_id")["study"].nunique()
print("subject_id values used in more than one study:", int((shared > 1).sum()))
print("Records carrying one of those values:",
      int(full["subject_id"].duplicated(keep=False).sum()))
print("Repeated (study, subject_id) pairs:",
      int(full.duplicated(["study", "subject_id"]).sum()))
for column, allowed in [("demo_race", {"0", "1"}), ("demo_gender", {"0", "1"}),
                        ("demo_firstgen", {"0", "1"})]:
    values = full[column].dropna().astype(str)
    extra = values[~values.isin(allowed)].value_counts()
    found = {code: int(n) for code, n in extra.items()}
    print(f"{column}: undocumented codes -> {found or 'none'}")
print("Smallest frac_nights_with_data:", round(full["frac_nights_with_data"].min(), 3))
print("Mean sleep: {:.1f} min ({:.0f} h {:.0f} min); paper reports 6 h 37 min".format(
    full["TotalSleepTime"].mean(), *divmod(full["TotalSleepTime"].mean(), 60)))
print("Share averaging under 6 hours: {:.1%} (paper: 21%)".format(
    (full["TotalSleepTime"] < 360).mean()))
print("Share averaging 8 hours or more: {:.1%} (paper: 5%)".format(
    (full["TotalSleepTime"] >= 480).mean()))

# ---------------------------------------------------------------------------
heading("FULL DATASET: tracking coverage (my 50% / 80% categories)")
coverage = full["coverage"].value_counts().reindex(COVERAGE_ORDER)
show(pd.DataFrame({"records": coverage,
                   "percent": (coverage / len(full) * 100).round(1)}))
print("\nCoverage by study:")
show(pd.crosstab(full["study"], full["coverage"])[COVERAGE_ORDER])
print("\nNights each average is based on (window length inferred), by coverage:")
show(full.groupby("coverage")["nights_recorded"].agg(["min", "median", "max"])
     .reindex(COVERAGE_ORDER))
print("\nAverage sleep and GPA by coverage:")
show(full.groupby("coverage")
     .agg(records=("sleep_hours", "size"),
          mean_sleep_hours=("sleep_hours", "mean"),
          sd_sleep_hours=("sleep_hours", "std"),
          mean_term_gpa=("term_gpa", "mean"))
     .reindex(COVERAGE_ORDER).round(2))

print("\nDo my cutoffs matter? Records in each group under other cutoffs:")
rows = {}
for high, low in [(0.80, 0.50), (0.90, 0.60), (0.70, 0.40)]:
    groups = full["frac_nights_with_data"].apply(categorize_coverage, args=(high, low))
    counts = groups.value_counts().reindex(COVERAGE_ORDER).fillna(0).astype(int)
    rows[f"high>={high:.0%}, low<{low:.0%}"] = counts.values
show(pd.DataFrame(rows, index=["high", "moderate", "low"]).T)

# ---------------------------------------------------------------------------
heading("FULL DATASET: course load (term_units)")
show(full.groupby("study")["term_units"]
     .agg(records="size", with_units="count", mean="mean", min="min", max="max")
     .round(1))
print("\nCorrelation of term_units with term_gpa within each study:")
show(full.dropna(subset=["term_units"]).groupby("study")
     .apply(lambda g: g["term_units"].corr(g["term_gpa"]), include_groups=False)
     .round(2).rename("r"))

# ---------------------------------------------------------------------------
heading("75-RECORD SAMPLE: checks")
print("Records:", len(sample))
show(sample["study"].value_counts().sort_index().rename("records"))
id_columns = ["study", "cohort", "subject_id"]
matched = sample[id_columns].merge(original[id_columns], on=id_columns, how="inner")
print("\nSample records found in the full dataset:", len(matched), "of", len(sample))
merged = sample.merge(original, on=id_columns, suffixes=("", "_full"))
same = all(
    merged[c].astype(str).equals(merged[c + "_full"].astype(str))
    for c in original_columns if c not in id_columns
)
print("Sample values match the full dataset:", same)
hours_ok = ((sample["TotalSleepTime"] / 60 - sample["sleep_hours_derived"]).abs()
            <= 0.0051).all()
print("sleep_hours_derived correct:", bool(hours_ok))
coverage_ok = (sample["frac_nights_with_data"].apply(categorize_coverage)
               == sample["sleep_data_coverage_audit"]).all()
print("sleep_data_coverage_audit correct:", bool(coverage_ok))


def list_missing(row):
    fields = [c for c in original_columns if pd.isna(row[c])]
    return "; ".join(fields) if fields else "none"


missing_ok = (sample.apply(list_missing, axis=1)
              == sample["audit_missing_original_fields"]).all()
print("audit_missing_original_fields correct:", bool(missing_ok))
for column in ["academic_load_context_available", "reason_for_sleep_pattern_available",
               "employment_context_available", "audit_note"]:
    print(f"{column}: {sample[column].nunique()} distinct value(s)")
print("Note: the sample cannot be recreated because no random seed was saved.")

# ---------------------------------------------------------------------------
heading("COMPARISON: 75-record sample vs. full dataset")
sample_coverage = sample["sleep_data_coverage_audit"].value_counts().reindex(COVERAGE_ORDER)
show(pd.DataFrame({
    "sample_records": sample_coverage,
    "sample_percent": (sample_coverage / len(sample) * 100).round(1),
    "full_records": coverage,
    "full_percent": (coverage / len(full) * 100).round(1),
}))
sample_missing = sample[original_columns].isna()
show(pd.DataFrame({
    "75-record sample": [str(v) for v in [
        len(sample), round(sample["TotalSleepTime"].mean() / 60, 2),
        round(sample["term_gpa"].mean(), 2),
        int(sample_missing.any(axis=1).sum()),
        int(sample["term_units"].isna().sum()),
    ]],
    "full dataset": [str(v) for v in [
        len(full), round(full["sleep_hours"].mean(), 2),
        round(full["term_gpa"].mean(), 2),
        int(missing.any(axis=1).sum()), int(full["term_units"].isna().sum()),
    ]],
}, index=["records", "mean sleep (hours)", "mean term GPA",
          "records with any missing value", "records missing term_units"]))
print("\nThe sample has 15 records per study, so Study 1 (77 of 634) is",
      "overrepresented and Studies 2 to 5 are underrepresented.")
print("\nAudit check complete.")
