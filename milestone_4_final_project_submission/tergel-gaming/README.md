# Gaming and academic life in U.S. colleges

Tergel Myagmarsaikhan · IS 310 · Group B5

[Read the essay](data-essay.qmd) · [Download the passage data](items.csv) · [View the audit](gaming-data-audit.ipynb)

This folder contains my 43 passages about gaming in college and my audit of a Kaggle dataset with 8,000 simulated students. I looked at what each source says about schoolwork and how the Kaggle creator built gaming time into grades.

## How the passages were selected

I switched from Reddit and TikTok to public web searches after running into access issues. I used campus news, wellness pages and a few national and parent-facing publications. I left out seven articles I couldn't access. The IDs skip I009 because that passage discussed school stress without mentioning gaming.

[items.csv](items.csv) contains 43 paraphrased passages from 19 sources. Each item has a passage ID, source ID, source details, a URL, a locator in the interpretation note and interpretive labels. A change in speaker or recommendation can start a new row. One passage can have two purposes. See the [codebook](codebook.md) for the categories.

I007 describes stress relief and belonging during midterms. Only stress relief appears in the primary-role chart. The speaker gives no academic outcome, so the row uses `not_stated`. An explicit claim of no effect would be `neutral`. Across the sample, 28 passages leave the academic effect unstated. Four sources account for 28 passages, so the counts depend heavily on selection and how articles were divided.

![Passage counts by primary gaming role and academic framing. Eight of fourteen passages on problematic gaming leave academic effects unstated.](chart_role_by_framing.png)

## Review limits

The 43 passages come from the [Milestone 2 dataset](../../milestone_2_initial_dataset_submission/tergel-gaming/items.csv). I personally checked all 43 passages against the original sources, including each paraphrase and its labels. All 43 rows are marked `verified = yes`. The dates in the notes refer to the earlier review. Use the URLs and passage notes to check individual labels. The Python script checks the structure of the data and can't tell whether a paraphrase is accurate.

Both summary tables include all 43 passages. Of these, 15 explicitly address schoolwork and 28 leave the academic effect unstated.

## Reproduce the analysis

Run these commands from this folder in a Python 3 environment.

```bash
python -m pip install pandas matplotlib jupyter
python validate.py
jupyter notebook gaming-data-audit.ipynb
```

- [validate.py](validate.py) checks identifiers, dates, categories, duplicate paraphrases and source consistency. It writes [role by academic framing](summary_role_by_framing.csv), [source type by role](summary_source_by_role.csv) and the chart. Both CSV tables count passages. Use `python validate.py --no-chart` to skip Matplotlib.
- Run all notebook cells in order. The notebook reads the local CSV and downloads version 2 of AI Explorer’s [Gaming vs Academic Performance](https://www.kaggle.com/datasets/aiexplorer77/gaming-vs-academic-performance). For offline use, put the version 2 archive beside the notebook as `kaggle-gaming-v2.zip`. The notebook compares daily schedules, shows the changes for student 23, groups grades by gaming time and counts passages and distinct sources by primary role.

The audit matches 8,000 simulated records by ID. After rounding the values to six decimal places, 249 students had different hours and none had a different grade. The lowest and highest gaming-time groups differ by 33.11 mean grade points. The creator built a heavy-gaming penalty into the simulation, so this difference cannot establish an effect on real students.

## Citation and reuse

Cite Tergel Myagmarsaikhan (2026), *When Does a Study Break Become a Distraction?*, gaming passage dataset and audit, IS 310 Group B5, University of Illinois Urbana-Champaign. Include the repository link and identify any changes.

Group B5’s original work uses [CC BY 4.0](../../LICENSE). Kaggle lists MIT terms for the simulation. The linked articles retain their own rights. Source links can reveal names omitted from paraphrases. Avoid identifying students or treating a source’s description of problematic play as a diagnosis.
