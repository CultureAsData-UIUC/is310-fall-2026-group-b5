# Data Dictionary

## Dataset Overview

This dataset contains 60 passages from public university websites, counseling resources, research, publications, and student health surveys. The dataset focuses on student mental health, sources of pressure, and academic performance. Each row represents one passage.

## Variables

| Variable | Data Type | Description |
| id | Integer | Unique number assigned to each passage |
| university | String | University associated with the source |
| source_title | String | Title of the original publication |
| source_url | String | Link to the original source |
| passage | String | Paraphrased information from the source |
| mental_health_concern | Categorical | Mental health concern mentioned |
| source_of_pressure | Categorical | Main source of pressure identified |
| academic_impact | Categorical | Academic effect mentioned in the passage |
| evidence_type | Categorical | Type of evidence provided by the source |
| notes | String | Additional information about the passage |

## Coding Categories

### Mental Health Concerns
- Stress
- Anxiety
- Depression
- Burnout
- Distress
- Not stated

### Sources of Pressure
- Academic
- Financial
- Personal
- Social
- Family
- Career
- Not stated

### Evidence Types
- General advice
- Survey
- Research
- Research summary
- Expert commentary
- Survey summary

## Missing Information
I used "Not stated" when a passage didn't directly mention
a specific concern, source of pressure, or academic impact.
I kept them because missing information is an
important part of my research question.

## Limitations
Some passages could fit into more than one category so assigning one main category may leave out other factors that contribute to a student's experience. Multiple passages also come from the same university or publication. Because of this, the dataset is not representative of all college students. The dataset includes different types of evidence. General advice should not be interpreted in the same way as findings from research or surveys.The results show how universities discuss student mental health rather than how frequently students experience specific mental health concerns.