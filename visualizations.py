
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("data/cleaned_student_data.csv")

# Create chart folder if it does not exist
os.makedirs("static/charts", exist_ok=True)

# Chart design
sns.set_theme(style="whitegrid")

# 1. Final Grade Distribution
plt.figure(figsize=(9, 5))

sns.histplot(data=df, x="G3", bins=20, kde=True)

plt.axvline(10, color="red", linestyle="--",
            label="Passing Grade (10)")

plt.title("Distribution of Final Student Grades")
plt.xlabel("Final Grade (G3)")
plt.ylabel("Number of Students")
plt.legend()

plt.tight_layout()
plt.savefig("static/charts/grade_distribution.png", dpi=150)
plt.close()


# 2. Study Time vs Average Final Grade
study_labels = {
    1: "Less than 2 hours",
    2: "2 to 5 hours",
    3: "5 to 10 hours",
    4: "More than 10 hours"
}

study_data = df.groupby("studytime", as_index=False)["G3"].mean()
study_data["Study Time"] = study_data["studytime"].map(study_labels)

plt.figure(figsize=(9, 5))

sns.barplot(data=study_data, x="Study Time", y="G3")

plt.title("Study Time vs Average Final Grade")
plt.xlabel("Weekly Study Time")
plt.ylabel("Average Final Grade")
plt.xticks(rotation=15)

plt.tight_layout()
plt.savefig("static/charts/study_time_performance.png", dpi=150)
plt.close()


# 3. Absences vs Final Grade
plt.figure(figsize=(9, 5))

sns.scatterplot(data=df, x="absences", y="G3")

plt.title("Student Absences vs Final Grade")
plt.xlabel("Number of Absences")
plt.ylabel("Final Grade (G3)")

plt.tight_layout()
plt.savefig("static/charts/absences_performance.png", dpi=150)
plt.close()


# 4. Previous Failures vs Average Final Grade
failure_data = df.groupby("failures", as_index=False)["G3"].mean()

plt.figure(figsize=(9, 5))

sns.barplot(data=failure_data, x="failures", y="G3")

plt.title("Previous Failures vs Average Final Grade")
plt.xlabel("Number of Previous Failures")
plt.ylabel("Average Final Grade")

plt.tight_layout()
plt.savefig("static/charts/failures_performance.png", dpi=150)
plt.close()


# 5. Pass and Fail Distribution
pass_count = (df["G3"] >= 10).sum()
fail_count = (df["G3"] < 10).sum()

plt.figure(figsize=(7, 5))

plt.pie(
    [pass_count, fail_count],
    labels=["Passed", "Failed"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Student Pass and Fail Distribution")

plt.tight_layout()
plt.savefig("static/charts/pass_fail_distribution.png", dpi=150)
plt.close()


print("\nAll 5 charts created successfully!")

print("\nChart files:")
for file in os.listdir("static/charts"):
    if file.endswith(".png"):
        print(file)
