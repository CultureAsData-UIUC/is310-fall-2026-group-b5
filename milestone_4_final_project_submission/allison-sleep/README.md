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
| `output/audit_output.txt` | Saved output of the script, used in the essay |

## Custom dataset: `cmu_variable_audit.csv`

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

## Running the audit

Requires Python 3 and pandas. Run this from this folder:

```bash
python3 code/audit_script.py
```

The script never changes the CSV files. It converts blank and whitespace-only cells (how the CMU file stores missing values) to missing values in memory. My 50% and 80% coverage cutoffs are my own choice, and the script also shows results under other cutoffs. The 75-record sample can't be recreated because no random seed was saved.

## Reuse

- My variable audit, code and writing are under the repository's CC BY 4.0 license.
- The CMU data comes from the [CMU S&DS Data Repository](https://cmustatistics.github.io/data-repository/psychology/cmu-sleep.html), which doesn't state a license. Check its terms before reusing it.
- Don't try to identify participants. IDs are unique only within a study.
- The sleep and GPA relationship in this data is an association, not proof that sleep causes grades.

**Suggested citation:** Qiu, A. (2026). *CMU sleep and GPA variable audit* [Data set and data essay]. IS 310 Culture As Data, Group B5, University of Illinois Urbana-Champaign. https://github.com/CultureAsData-UIUC/is310-fall-2026-group-b5

## AI use

Claude (Anthropic) drafted the variable audit rows from the CMU repository page and the PNAS methods and extended the audit script to check all 634 records and treat blank cells as missing. Claude also wrote an initial draft of the essay, which gave me a framework and an idea of how to frame my argument. I then rewrote most of the essay in my own words, including the course-units paragraph on how course units represent only part of academic workload and leave out things like deadlines, exams and work shifts. I compared the coverage counts in the essay and my slide with `output/audit_output.txt`, checking which came from the 75-record sample and which from the full dataset, and confirmed the full-dataset average (6 h 37 min) and the share under six hours (about 21%) against the original paper.

## References

Creswell, J. D., et al. (2023). Nightly sleep duration predicts grade point average in the first year of college. *PNAS, 120*(8), e2209123120. https://doi.org/10.1073/pnas.2209123120

Zheng, S. (2023). *Nightly sleep time and GPA in first-years*. CMU S&DS Data Repository. https://cmustatistics.github.io/data-repository/psychology/cmu-sleep.html
