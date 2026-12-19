# Sleep and GPA: CMU Variable Audit

Allison Qiu · IS 310 Culture As Data, Fall 2026 · Group B5

This project documents and audits *Nightly Sleep Time and GPA in First-Year College Students*, a dataset of 634 first-year students from three U.S. universities who wore Fitbits for about a month in a spring term (2016 to 2019). Read the [data essay](data-essay.qmd) for the argument and findings.

## Files

| File | What it is |
|---|---|
| `data-essay.qmd` | Final data essay |
| `data/cmu_variable_audit.csv` | **Custom dataset.** One row per CMU field, documenting what it measures and where that comes from |
| `data/cmu-sleep.csv` | The original CMU dataset, unchanged |
| `data/cmu_sleep_audit_75.csv` | My Milestone 2 sample of 75 records with seven added audit columns, kept for comparison |
| `code/audit_script.py` | Audits all 634 records and checks the 75-record sample |
| [`notebooks/audit_notebook.ipynb`](notebooks/audit_notebook.ipynb) | Runs the audit script, points to the coverage and course-units results, and checks the variable audit against the CMU file and the essay |
| `output/audit_output.txt` | Saved output of the script, used in the essay |

## Custom dataset: `cmu_variable_audit.csv`

**Why one row per field:** my Milestone 2 dataset was a 75-record sample with seven added audit columns, but four of those columns had the same value in every row. They described the dataset, not the students. Following instructor feedback, I made the variables the records instead. The structure follows the idea of a datasheet (Gebru et al., 2021): documentation of how and why a dataset was made, here written from a user's side rather than by its creators.

**Format:** CSV, UTF-8, one row per field of `cmu-sleep.csv` (15 rows). I chose CSV because every row has the same fields and the file opens in any tool. Longer text cells are quoted.

| Column | Meaning |
|---|---|
| `field` | Column name in `cmu-sleep.csv` |
| `variable_group` | identifier, demographic, sleep, tracking coverage, academic or academic workload |
| `what_it_measures` | What the field records, in plain language |
| `units_or_codes` | Units, scale or code meanings |
| `how_it_was_constructed` | How the value was produced, as far as the documentation explains |
| `definition_source` | Where the definition comes from: the CMU repository page, the PNAS methods, or both |
| `what_the_data_shows` | What I found when I checked the field against the data |
| `context_left_out` | What the field can't capture |
| `verification_status` | `documented_and_checked`, `partly_documented`, `documented_not_checkable` or `contradicts_documentation` |
| `open_questions` | Anything I couldn't verify |

**From cultural material to data:**
1. **Documentation to working notes:** I read the CMU repository's variable descriptions and the methods section of Creswell et al. (2023). For each field, I noted what each source said.
2. **Notes to records:** I compared those definitions with the data using `audit_script.py` and recorded agreements, gaps and contradictions in one row per field.

**Limits:** I couldn't access the paper's online supplement (Table S1 lists each study's tracking dates), so the window lengths (28 to 30 nights) are inferred: for each study, only one length turns every student's fraction into whole nights. The averaging period for daytime sleep is also unconfirmed. Both are marked in `open_questions`.

**Manual check of `term_units`:** I checked this row myself against the data and sources:
1. In `data/cmu-sleep.csv`, `term_units` is blank for the Study 4 (Notre Dame) records and filled in for the other studies.
2. The values look typical for each school: about 38 to 73 units at Carnegie Mellon and 5 to 19 credits at Washington.
3. The CMU repository page defines `term_units` but doesn't mention that Notre Dame has no units.
4. The paper's Results section says Study 4 did not collect these data.
5. None of the paper's three university subsections in Materials and Methods says who supplied course units. They name GPA, Carnegie Mellon's unspecified "other institutional variables" and Notre Dame's course grades, and say Notre Dame didn't provide course credits.

Because of check 5, I changed the row's construction note from "Registrar records" to "not documented" and its status from `documented_and_checked` to `partly_documented`. This check covers `term_units` only, not `Zterm_units_ZofZ` or how GPA was calculated.

## Running the audit

Requires Python 3 and pandas. Run this from this folder:

```bash
python3 code/audit_script.py
```

The script never changes the CSV files. It converts blank and whitespace-only cells (how the CMU file stores missing values) to missing values in memory. My 50% and 80% coverage cutoffs are my own choice, and the script also shows results under other cutoffs. The 75-record sample can't be recreated because no random seed was saved.

### Notebook

[`notebooks/audit_notebook.ipynb`](notebooks/audit_notebook.ipynb) runs the same script, so its results always match the script's. It checks the report against `output/audit_output.txt` and shows where to find the full-dataset coverage counts and the `term_units` missingness by study. It also checks the custom dataset: one row per CMU column, no blank cells, only the four documented statuses, and status counts that match the essay's table. It needs Jupyter as well as pandas (`pip install pandas jupyter`). To run it from a clean kernel, open it from the `notebooks/` folder and choose **Kernel → Restart Kernel and Run All Cells**, or run this from this folder:

```bash
python3 -m nbconvert --to notebook --execute notebooks/audit_notebook.ipynb --output audit_notebook.ipynb
```

## Reuse

- My variable audit, code and writing are under the repository's CC BY 4.0 license.
- The CMU data comes from the [CMU S&DS Data Repository](https://cmustatistics.github.io/data-repository/psychology/cmu-sleep.html), which doesn't state a license. Check its terms before reusing it.
- Don't try to identify participants. IDs are unique only within a study.
- The sleep and GPA relationship in this data is an association, not proof that sleep causes grades.

**Suggested citation:** Qiu, A. (2026). *CMU sleep and GPA variable audit* [Data set and data essay]. IS 310 Culture As Data, Group B5, University of Illinois Urbana-Champaign. https://github.com/CultureAsData-UIUC/is310-fall-2026-group-b5

## AI use

I wrote the first draft and used Claude and ChatGPT for revision feedback. I kept some of Claude’s wording in the opening sections, and Claude helped draft variable-audit entries and extend my Python script. I checked the sleep-tracking coverage counts against the saved audit output and compared two full-dataset results with the original paper: average nightly sleep and the percentage of students who averaged under six hours.

## References

Creswell, J. D., et al. (2023). Nightly sleep duration predicts grade point average in the first year of college. *PNAS, 120*(8), e2209123120. https://doi.org/10.1073/pnas.2209123120

Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé III, H., & Crawford, K. (2021). Datasheets for datasets. *Communications of the ACM, 64*(12), 86–92. https://doi.org/10.1145/3458723

Zheng, S. (2023). *Nightly sleep time and GPA in first-years*. CMU S&DS Data Repository. https://cmustatistics.github.io/data-repository/psychology/cmu-sleep.html
