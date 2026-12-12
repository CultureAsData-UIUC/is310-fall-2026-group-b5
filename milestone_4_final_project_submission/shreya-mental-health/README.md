# Mental Health and Academic Performance

## Project Overview
For my individual project, I wanted to look at the
relationship between mental health and academic performance
among college students. Since I am a college student, I was
interested in understanding where students' stress comes
from and how it can affect their academics. I also really wanted to see how much of this information is included in existing datasets and what parts of students' experiences are being left out.

## Research Question
What are the different sources of stress that college students experience, and what information about their academic experiences is missing from mental health data?

## Data Collection
My dataset has of 60 passages from public university websites, counseling resources, research publications, and student health surveys. I separated the passages into different categories based
on the mental health concern, what was causing the
pressure, how it affected academics, and the type of
evidence provided. If a source did not mention something, I labeled it as "Not stated" because I did not want to make assumptions.

## Methodology
I used Python and Pandas to go through my dataset and
see how often each category appeared. I also checked
for duplicate IDs to make sure each entry had its own ID. I then used Matplotlib to create two graphs. The first gdraph shows the different sources of pressure mentioned in the passages. The second graph shows how many passages actually mentioned an academic impact.

## Key Findings
- Academic pressure was mentioned in 12 passages.
- Financial pressure was mentioned in 10 passages.
- 20 passages did not mention a specific source of pressure.
- Stress was the most common mental health concern,
  appearing in 35 passages.
- 37 out of 60 passages did not mention an academic impact.
- 39 out of 60 passages provided general advice.

I expected academic pressure to be the most commonly mentioned source of pressure because of how much emphasis is placed on doing well in college. Something that stood out to me was how often financial
pressure was mentioned. It was interesting to see how
factors outside of the classroom could also play a role
in students' mental health. I was also surprised that more than half of the passages
did not directly mention how mental health affected
students academically.

## Visualizations

### Sources of Pressure
![Sources of Pressure](visualizations/sources_of_pressure.png)

### Academic Impact

![Academic Impact](visualizations/academic_impact.png)

## Limitations

One thing I realized while working on this project was
that it can be difficult to separate students' experiences
into specific categories. For example, a student who is worried about losing their scholarship could be experiencing both academic and
financial pressure. By placing that experience into one
category, other important information could be left out. Another limitation is that a lot of the university
resources provided general advice rather than information
from actual research. Some of the passages also came from the same universities and publications. Because of this, my findings show what
was discussed in the sources I selected rather than what
all college students experience. The individual passages still need to be checked against their original sources before the analysis is finalized.

## Project Files
- data/student_mental_health.csv: My custom dataset
- mental_health_analysis.py: Python code used for my analysis
- data_dictionary.md: Explanation of my dataset and categories
- visualizations/: Graphs created using my dataset

## How to Run
Install the required libraries:

    python -m pip install pandas matplotlib

Run the Python file:

    python mental_health_analysis.py

## Conclusion
Going into this project, I mainly wanted to understand
how mental health affects academic performance. As I
worked on the project, I became more interested in what
the data was not telling us. 2 students could have the same GPA and experience similar levels of stress but be dealing with completely
different situations. I think it is important to consider these differences because looking at numbers alone does not always give
us a full understanding of what students are going through.