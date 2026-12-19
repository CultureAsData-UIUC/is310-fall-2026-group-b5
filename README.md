# What Gets Lost When Student Life Becomes Data

**IS 310 Culture As Data, Fall 2026 · Group B5**  
Tergel Myagmarsaikhan · Cici Zhu · Allison Qiu · Shreya Achar

This repository holds our group's final project for IS 310 at the University of Illinois Urbana-Champaign. Each of us created a dataset from public cultural material, audited an existing dataset, and wrote a data essay. Together we wrote a set of principles for working with this kind of data.

## Our shared cultural data type

We worked with **student behavior and performance data**: datasets that turn gaming, social media use, sleep, and mental health into numbers and connect them to grades or "productivity." We also studied the public advice, campus journalism, and wellness pages that decide what counts as a good or bad habit in college. Our scope is U.S. university students.

We started out asking which habits affect grades. We ended up asking **how student life gets measured, and who decides what counts as success, distraction, or productivity.** Across all four projects, the same pattern kept showing up: the numbers in existing datasets record *how much*, but not *why*.

## Collective principles

Full version: [collective-principles.md](collective-principles.md)

1. **Consider the context behind the data.** The same numbers can reflect different circumstances in students' lives.
2. **Understand where the data comes from.** How data is collected, categorized, or generated affects what it can tell us.
3. **Avoid labeling behaviors as simply good or bad.** Gaming, social media, and other habits can serve different purposes depending on the situation.
4. **Recognize what the data cannot tell us.** Not everything is measurable, and a relationship between two variables doesn't mean one causes the other.
5. **Be transparent and respect student privacy.** Clearly document research decisions and limitations while protecting students' personal information.

## Individual projects

| Project | Author | Data essay | Custom dataset | Audit |
|---|---|---|---|---|
| Gaming | Tergel Myagmarsaikhan | [data-essay.qmd](milestone_4_final_project_submission/tergel-gaming/data-essay.qmd) | [items.csv](milestone_4_final_project_submission/tergel-gaming/items.csv) | [Kaggle *Gaming vs Academic Performance*](milestone_4_final_project_submission/tergel-gaming/gaming-data-audit.ipynb) |
| Social media | Cici Zhu | [data-essay.qmd](milestone_4_final_project_submission/cici-social-media/data-essay.qmd) | [items.csv](milestone_4_final_project_submission/cici-social-media/data/items.csv) | [Kaggle *Student Productivity & Digital Distraction*](milestone_4_final_project_submission/cici-social-media/notebooks/audit_kaggle.ipynb) |
| Sleep | Allison Qiu | [data-essay.qmd](milestone_4_final_project_submission/allison-sleep/data-essay.qmd) | [cmu_variable_audit.csv](milestone_4_final_project_submission/allison-sleep/data/cmu_variable_audit.csv) | [CMU *Nightly Sleep Time and GPA*](milestone_4_final_project_submission/allison-sleep/code/audit_script.py) (634 first-years, 3 U.S. universities, Fitbit data) |
| Mental health | Shreya Achar | [data-essay.qmd](milestone_4_final_project_submission/shreya-mental-health/data-essay.qmd) | [student_mental_health.csv](milestone_4_final_project_submission/shreya-mental-health/data/student_mental_health.csv) | Kaggle *University Students Mental Health* |

## How this repository is organized

```
├── README.md                    ← you are here
├── LICENSE
├── collective-principles.md     ← our group principles
├── group-work-log.md            ← meetings, decisions, division of labor
├── milestone_1_collective_and_individual_topic_selection/   ← planning document and feedback
├── milestone_2_initial_dataset_submission/                  ← first versions of each dataset
└── milestone_4_final_project_submission/                    ← final version of each project
    └── <name-topic>/            ← each person's essay, dataset, code, and documentation
```

The Milestone 1 and 2 folders are kept as a record of how our projects changed. **Use the files in `milestone_4_final_project_submission/`** for the final versions. Each project folder's README explains its fields and how to rerun its code.

## Reuse guidelines

- Our custom datasets record **how sources talk about student habits**. They are not evidence of what students actually do or what affects grades.
- Paraphrased passages link to their original pages. Check the URLs before citing, since pages move. Don't republish the original pages' text.
- Several audited datasets are synthetic or come from specific research studies. Read the audit write-ups before reusing them.
- Don't try to identify any person from these datasets.
- Please cite the individual project you use. Each project README includes a suggested citation.

## License

Our own work in this repository (our datasets, code, documentation, and essays) is licensed under the license in [LICENSE](LICENSE). Third-party datasets included for auditing keep their original licenses, which are listed in each project's README. For example, the Kaggle *Student Productivity & Digital Distraction Dataset* is CC0.
