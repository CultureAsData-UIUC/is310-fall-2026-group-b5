from pathlib import Path

import pandas as pd

# Find the data files next to this script, so it runs from any folder
folder = Path(__file__).parent


# Load a CSV and turn blank or whitespace-only cells into real missing values.
# The CMU file stores missing values as a single space, which pandas does not
# count as missing. This only changes the copy in memory, not the CSV itself.
def load_clean(filename):
    data = pd.read_csv(folder / filename)
    return data.replace(r"^\s*$", pd.NA, regex=True)


# My audit categories (the 50% and 80% cutoffs are my choice, not CMU's)
def categorize_coverage(fraction):
    if fraction >= 0.80:
        return "high (>= 80%)"
    elif fraction >= 0.50:
        return "moderate (50%-<80%)"
    else:
        return "low (<50%)"


original = load_clean("cmu-sleep.csv")
sample = load_clean("cmu_sleep_audit_75.csv")
original_columns = original.columns.tolist()

# ----- Part 1: Audit the full dataset -----

print("===== FULL DATASET =====")
print("Records:", len(original))

print("\nRecords per study group:")
print(original["study"].value_counts().sort_index().to_string())

# Add the derived fields to every record
original["sleep_hours_derived"] = (original["TotalSleepTime"] / 60).round(2)
original["sleep_data_coverage_audit"] = original["frac_nights_with_data"].apply(
    categorize_coverage
)

print("\nAverage nightly sleep:")
print(round(original["sleep_hours_derived"].mean(), 2), "hours")

print("\nSleep data coverage:")
print(original["sleep_data_coverage_audit"].value_counts().to_string())

print("\nSleep data coverage by study:")
print(
    pd.crosstab(original["study"], original["sleep_data_coverage_audit"]).to_string()
)

# Count missing values overall, then by study to see where they are concentrated
missing = original[original_columns].isna()
missing_totals = missing.sum()
missing_columns = missing_totals[missing_totals > 0].index.tolist()

print("\nMissing values in original columns:")
print(missing_totals[missing_columns].to_string())
print("Records with at least one missing value:", missing.any(axis=1).sum())

print("\nMissing values by study:")
print(missing[missing_columns].groupby(original["study"]).sum().to_string())

# ----- Part 2: Check the 75-record sample -----

print("\n===== 75-RECORD SAMPLE =====")
print("Records:", len(sample))

print("\nRecords per study group:")
print(sample["study"].value_counts().sort_index().to_string())

# Check that every sampled record came from the original dataset
id_columns = ["study", "cohort", "subject_id"]
matched = sample[id_columns].merge(
    original[id_columns].drop_duplicates(), on=id_columns, how="inner"
)
print("\nRecords found in original dataset:", len(matched), "out of", len(sample))

# Check the sleep duration conversion from minutes to hours
# Allow small differences caused by rounding to 2 decimal places
calculated_hours = sample["TotalSleepTime"] / 60
hours_correct = (
    (calculated_hours - sample["sleep_hours_derived"]).abs() <= 0.0051
).all()
print("Sleep hours calculated correctly:", hours_correct)

# Check sleep data coverage categories
coverage_correct = (
    sample["frac_nights_with_data"].apply(categorize_coverage)
    == sample["sleep_data_coverage_audit"]
).all()
print("Sleep coverage categories correct:", coverage_correct)


# Check that audit_missing_original_fields lists the fields that are missing
def list_missing_fields(row):
    fields = [column for column in original_columns if pd.isna(row[column])]
    return "; ".join(fields) if fields else "none"


missing_correct = (
    sample.apply(list_missing_fields, axis=1)
    == sample["audit_missing_original_fields"]
).all()
print("Missing fields recorded correctly:", missing_correct)

print("\nAverage nightly sleep:")
print(round(sample["sleep_hours_derived"].mean(), 2), "hours")

print("\nSleep data coverage:")
print(sample["sleep_data_coverage_audit"].value_counts().to_string())

sample_missing = sample[original_columns].isna()
sample_totals = sample_missing.sum()
print("\nMissing values in original columns:")
print(sample_totals[sample_totals > 0].to_string())
print("Records with at least one missing value:", sample_missing.any(axis=1).sum())

print("\nAudit check complete!")
