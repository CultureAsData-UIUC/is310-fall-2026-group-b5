# Existing Dataset Audit

## Dataset Overview
For my existing dataset, I chose the University Students Mental Health dataset from Kaggle. I chose this dataset because it includes information about students' mental health, academic performance, study habits, and access to mental health support.

Source: https://www.kaggle.com/datasets/junnn0126/university-students-mental-health

## What the Dataset Includes
The dataset has 1,000 records and 16 columns. 
- Age and gender
- Course and year of study
- CGPA
- Depression and anxiety
- Panic attacks
- Access to specialist treatment
- Mental health support
- Sleep quality
- Study stress levels
- Study hours per week
- Academic engagement
- Frequency of mental health symptoms

I used Python and Pandas to look through the dataset and check for missing values. I found that none of the 16 columns contained missing values.

## What Is Missing?
Something that stood out to me was that even though there were no missing values, there was still a lot of information missing about students' experiences. For example, the dataset includes students' study stress levels but does not explain what is causing their stress. It does not include information about financial difficulties, family expectations, personal pressure, or responsibilities outside of school. The dataset also includes whether students have mental health support or receive specialist treatment. However, it does not explain why some students might not have access to these resources. 2 students could have the same stress level but be dealing with completely different situations. Looking at their stress levels alone would not give us a full understanding of what they are going through.

## Data Collection and Reliability
Another thing I wanted to consider was where the data came from and how it was collected. The CSV includes a timestamp, but that alone does not tell me how participants were selected, which universities they attended, or whether all the variables came from actual student responses. Without understanding how the dataset was created, it is difficult to know how representative it is of college students.

## Comparison With My Custom Dataset
My custom dataset contains 60 passages from public university resources. Unlike the Kaggle dataset, I included categories that focus on the different sources of pressure students experience.Academic pressure was mentioned in 12 passages, while financial pressure was mentioned in 10. Other passages discussed social pressure, family expectations, personal pressure, and career concerns.I thought this was interesting because the Kaggle dataset measures students' stress levels but does not separate stress into these different categories. At the same time, my dataset has its own limitations. Out of the 60 passages, 37 did not directly mention an academic impact, and 39 provided general advice rather than original research. The Kaggle dataset provides more structured information about mental health and academic performance, while my dataset provides more context about what may contribute to students' mental health concerns.

## Main Takeaway
Before working on this project, I mainly thought about missing data as empty cells in a dataset. However, looking at these two datasets made me realize that a dataset can have no empty cells and still be missing important information. I think both datasets are useful, but neither gives us a complete understanding of students' experiences on its own. It is important to consider what information was collected, what was left out, and how that could affect the conclusions we draw.