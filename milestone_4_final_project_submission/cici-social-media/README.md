# How U.S. Colleges Talk About Social Media (Productive vs Distracting)

IS 310 Culture As Data, Fall 2026 · Group B5 · Cici Zhu

Hi! This is my final project folder. It has the dataset I made, my audit of an existing Kaggle dataset, and my data essay. If you just want the story of the project, read my essay ([data-essay.qmd](data-essay.qmd)). This README is more for anyone who wants to actually use or rerun my data.

## What's in this folder

| Path | What it is |
|---|---|
| `data-essay.qmd` | My final data essay |
| `data/items.csv` | **My custom dataset:** 64 passages from 40 public college web pages |
| `data/boundary_rule_dimensions.csv` | The 26 "rules" from my passages, grouped into types (timing, purpose, etc.) |
| `data/summary_*.csv` | Summary tables made by `code/script.py` |
| `data/existing/student_productivity_distraction_dataset_20000.csv` | **The dataset I audited** (from Kaggle, CC0), downloaded November 20, 2026 |
| `data/audit_evidence_log.csv` | Each claim I checked about the Kaggle dataset and whether it held up |
| `code/script.py` | Checks my dataset for mistakes and makes the summary tables and chart |
| `notebooks/audit_kaggle.ipynb` | My audit of the Kaggle dataset |
| `images/` | Charts used in my essay |

If you want to rerun everything, you'll need pandas, matplotlib, and scikit-learn (plus Jupyter for the notebook):

```
cd code
python script.py
cd ../notebooks
jupyter nbconvert --to notebook --execute audit_kaggle.ipynb --inplace
```

## Part 1: My custom dataset

### What it is

My dataset has 64 passages from 40 public web pages where U.S. colleges, campus offices, student newspapers, and a couple of platforms (Facebook and TikTok) give students advice about social media and phones. Each row is one passage, meaning one piece of advice or one claim, and I wrote each one as a paraphrase instead of copying it.

The question I wanted to answer was: when do colleges call social media a distraction, and when do they call it something useful? I got interested in this because three hours on social media could be a group chat for a project, a LinkedIn session before a career fair, or just scrolling TikTok in bed, but most datasets about students would only record "3 hours."

My original plan was actually a diary study with UIUC students, but after Milestone 1 feedback I realized collecting my classmates' routines for a public dataset would cause privacy problems. So I switched to public advice instead!

### How I found my sources

I collected pages between October 21 and November 3, 2026. I searched in four groups:

1. study tips about phones and social media
2. counseling and wellbeing pages
3. career services (a lot of LinkedIn advice!)
4. community and belonging for new students

I kept pages that were public, in English, from or about U.S. colleges, and actually told students how to think about social media or phone use. I skipped pages I couldn't open, pages outside the U.S., and passages that only mentioned social media in passing. I stopped once each group had enough passages to compare (at least 9 for each main purpose), mostly because of the Milestone 2 timeline.

### How the web pages became data

There were basically two steps. First, I read each page and picked out passages that gave advice, made a claim, or gave an example about social media. I paraphrased each one and kept the URL. This is the step where a lot gets lost (the exact wording, the tone, the pictures, the rest of the article), which is why every row keeps its link so you can go back to the original.

Second, I turned each paraphrase into a row in `items.csv` and labeled it with set categories so the passages could be counted and compared. I also kept a few free-text fields (like `boundary_rule` and `interpretation_note`) for details that the categories would flatten.

### What each column means

| Column | What it means |
|---|---|
| item_id | Row ID (I001 to I064) |
| source_id | Which page it came from (S01 to S40). Rows with the same ID are from the same page |
| institution, source_type, source_title, url, access_date, publication_date | Where the passage came from. `publication_date` can be a full date, a month, a year, or `unknown` |
| passage_paraphrase | My paraphrase of the passage (no direct quotes) |
| stated_purpose | What the passage says social media is being used for: study_focus, procrastination, wellbeing, news_following, professional_networking, or community_belonging |
| boundary_framing | Whether it calls social media distracting, productive, or conditional ("it depends") |
| boundary_rule | What it depends on (like timing or intention), or "none stated" |
| imagined_audience | Who the passage seems to be written for |
| speaker_role | Whose voice it is: institution, staff, student, columnist, journalist, interviewee_unspecified, outside_expert, or platform |
| evidence_cited | What backs up the claim: none, anecdote, staff_expertise, interviewee_opinion, statistic_unsourced, statistic_sourced, research_unnamed, or research_named |
| responsibility_frame | Who is supposed to do something about it: individual, shared, institutional, platform_design, or unstated |
| interpretation_note | My notes on why I labeled it that way |
| alternative_label | For tricky rows, another label that could also work and why (blank for most rows) |

### Decisions I had to make

The biggest choice I made was adding a "conditional" category. At first I thought passages would just be "good" or "bad," but a lot of advice actually says social media is fine sometimes. For example, one passage says to take scheduled 15-minute social media breaks (I003). If I only had two options, I would have had to force that into one side, which wouldn't really be accurate.

For `stated_purpose`, I went by what the passage itself says. If a passage didn't say why someone was using social media, I used the context around it instead of guessing what the writer meant.

Some passages were honestly really hard to label, so I picked one label for counting and wrote the other option in `alternative_label` (9 rows have one). For example, I027 says some break activities help, but social media "may have the opposite effect." I labeled it conditional because it's about breaks, but you could also argue it's just distracting.

I also had to figure out the difference between a few similar fields. `staff_expertise` is for when a staff member's job is what makes the claim believable, and `interviewee_opinion` is for when someone is quoted without a clear role. Then `speaker_role` just records whose voice the passage is in, so student experiences and official college advice don't get mixed together.

For responsibility, `individual` means the student is told to change something (like putting their phone away), `institutional` means the college offers help (like a LinkedIn workshop or lending a timer), and `shared` means both.

### What changed since Milestone 2

- I added the `speaker_role` and `alternative_label` columns, based on my professor's feedback.
- I fixed I007's evidence label from `research_named` to `research_unnamed`, since the passage mentions studies without naming them.
- I added a version of my chart where each page only counts once, so pages with three passages don't count three times. The main pattern still holds: study-focus passages are 21 of 22 distracting or conditional when each page counts once (24 of 25 when counting every passage), and networking and community are 18 of 24 productive (20 of 26).
- I reorganized everything into `data/`, `code/`, `notebooks/`, and `images/` folders.

### What I found

- When the advice is about studying, social media is almost always distracting or conditional (24 of 25 passages). When it's about networking or finding community, it's mostly productive (20 of 26).
- When advice calls social media distracting, it usually tells the individual student to fix it (18 of 22). When it calls it productive, it more often points to college services (10 of 21).
- 27 of the 64 passages don't cite any evidence at all! The 3 statistics without sources all support productive framings (mostly LinkedIn recruiter numbers).

One thing to keep in mind is that I searched for each kind of advice separately, so the total number of "distracting" vs "productive" rows mostly reflects how I searched. The comparison between purposes is the part that actually means something.

### Limitations

- My sources come from search results, so it's not a random sample, and pages that show up high in search results are probably overrepresented.
- I didn't save my exact search terms.
- 8 of the 64 rows have unknown publication dates. About a third of the dated rows are from 2020 to 2021, so there's a lot of remote-learning advice, and I don't have any rows from 2022 or 2023.
- Campus newspapers make up 31 of my 64 passages, while counseling pages, news articles, and platform announcements only have 2 each, so I can't say much about those groups.
- Student voices mostly show up through colleges and newspapers that chose to publish them.
- Paraphrasing helps protect students who were quoted, but since I kept the URLs, someone could still find the original. I didn't keep any names.

### How to reuse this

Please use this data to study how colleges talk about student technology use, not as proof of what students actually do or what affects their grades. Check the URLs before citing anything, since web pages move or disappear. Also, please don't republish the original pages' text.

## Part 2: My audit

For my audit, I looked at the Kaggle *Student Productivity & Digital Distraction Dataset* (by Mansehaj Preet, CC0, 20,000 rows, 18 columns). All the details are in [notebooks/audit_kaggle.ipynb](notebooks/audit_kaggle.ipynb), and every claim I checked is in [data/audit_evidence_log.csv](data/audit_evidence_log.csv). Here's what I found:

- The Kaggle page says the data is synthetic (made with Python), and the data is consistent with that, since almost none of the columns are related to each other. That alone doesn't prove it, but it fits.
- I figured out the formula for `productivity_score`, and it matches all 20,000 rows: `4*study + 2.5*sleep - 1.5*phone + 0.15*attendance - stress + 0.3*focus`, rescaled to 0 to 100. The surprising part is that **social media, YouTube, and gaming hours don't count at all**, even though the dataset is named for digital distraction!
- `final_grade` isn't related to any other column, not even study hours.
- `student_id` just counts from 1 to 20,000.
- A dataset on Mendeley Data (Khalil, 2026) used this Kaggle dataset as one of its three sources and matched records "on unique identifiers," but it doesn't mention that this data is synthetic.
- Only 2 of the 26 rules in my passages are about *amount* of use, which is the only thing the Kaggle data actually records.

## References

Feng, S., Wong, Y. K., Wong, L. Y., & Hossain, L. (2019). The Internet and Facebook usage on academic distraction of college students. *Computers & Education, 134*, 41–49. https://doi.org/10.1016/j.compedu.2019.02.005

Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé III, H., & Crawford, K. (2021). Datasheets for datasets. *Communications of the ACM, 64*(12), 86–92. https://doi.org/10.1145/3458723

Junco, R. (2012). The relationship between frequency of Facebook use, participation in Facebook activities, and student engagement. *Computers & Education, 58*(1), 162–171. https://doi.org/10.1016/j.compedu.2011.08.004

Khalil, E. (2026). *A Multidimensional Integrated Dataset of Behavioral and Performance for Academic Student* (Version 2) [Data set]. Mendeley Data. https://doi.org/10.17632/hy72mnwt28.2

Preet, M. (n.d.). *Student Productivity & Digital Distraction Dataset* [Data set]. Kaggle. https://www.kaggle.com/datasets/sehaj1104/student-productivity-and-digital-distraction-dataset (CC0; accessed November 20, 2026)

Rawson, K., & Muñoz, T. (2019). Against cleaning. In M. K. Gold & L. F. Klein (Eds.), *Debates in the digital humanities 2019* (pp. 279–292). University of Minnesota Press. https://doi.org/10.5749/j.ctvg251hk.26