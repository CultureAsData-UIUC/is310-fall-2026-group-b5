import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/student_mental_health.csv")

print("Total passages:", len(df))
print("Duplicate IDs:", df["id"].duplicated().sum())

print("\nSources of Pressure:")
print(df["source_of_pressure"].value_counts())

print("\nMental Health Concerns:")
print(df["mental_health_concern"].value_counts())

print("\nAcademic Impact:")
print(df["academic_impact"].value_counts())

print("\nEvidence Types:")
print(df["evidence_type"].value_counts())

pressure = df["source_of_pressure"].value_counts()

colors = [
    "#F4A6C1" if category in ["Academic", "Personal"]
    else "#D3D3D3" if category == "Not stated"
    else "#F9DF85"
    for category in pressure.index
]

plt.figure(figsize=(10, 6))

bars = plt.barh(pressure.index, pressure.values,
                color=colors)

plt.bar_label(bars, padding=4)
plt.gca().invert_yaxis()

plt.title("Sources of Pressure Among College Students")
plt.xlabel("Number of Passages")
plt.ylabel("Source of Pressure")
plt.xlim(0, 23)

plt.tight_layout()

plt.savefig(
    "visualizations/sources_of_pressure.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

impact = df["academic_impact"].apply(
    lambda x: "Not stated" if x == "Not stated"
    else "Academic impact mentioned"
).value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    impact.values,
    labels=impact.index,
    colors=["#F4A6C1", "#F9DF85"],
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"edgecolor": "white", "width": 0.45}
)

plt.title("Academic Impact in University Sources")

plt.tight_layout()

plt.savefig(
    "visualizations/academic_impact.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

kaggle = pd.read_csv("data/kaggle_mental_health.csv")

print("\nKaggle Dataset Analysis")
print("Total records:", len(kaggle))
print("Total columns:", len(kaggle.columns))
print("Missing values:", kaggle.isna().sum().sum())
print("Duplicate rows:", kaggle.duplicated().sum())

print("\nDepression:")
print(kaggle["Depression"].value_counts())

print("\nAnxiety:")
print(kaggle["Anxiety"].value_counts())

print("\nMental Health Support:")
print(kaggle["HasMentalHealthSupport"].value_counts())

print("\nSpecialist Treatment:")
print(kaggle["SpecialistTreatment"].value_counts())

print("\nStudy Stress Levels:")
print(kaggle["StudyStressLevel"].value_counts())

print("\nCGPA:")
print(kaggle["CGPA"].value_counts())

print("\nAverage Study Hours Per Week:")
print(kaggle["StudyHoursPerWeek"].mean())

support = kaggle["HasMentalHealthSupport"].value_counts()
treatment = kaggle["SpecialistTreatment"].value_counts()

comparison = pd.DataFrame({
    "Yes": [support.get(1, 0), treatment.get(1, 0)],
    "No": [support.get(0, 0), treatment.get(0, 0)]
}, index=["Mental Health Support", "Specialist Treatment"])

ax = comparison.plot(
    kind="barh",
    stacked=True,
    color=["#F4A6C1", "#F9DF85"],
    figsize=(10, 5)
)

for container in ax.containers:
    ax.bar_label(container, label_type="center")

plt.title("Mental Health Support and Specialist Treatment")
plt.xlabel("Number of Records")
plt.ylabel("")
plt.legend()
plt.tight_layout()

plt.savefig(
    "visualizations/mental_health_support.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nSupport and treatment comparison:")
print(pd.crosstab(
    kaggle["HasMentalHealthSupport"],
    kaggle["SpecialistTreatment"]
))