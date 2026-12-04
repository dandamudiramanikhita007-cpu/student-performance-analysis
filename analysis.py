
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("data/cleaned_student_data.csv")

print("\n========== STUDENT ACADEMIC PERFORMANCE ANALYSIS ==========")

# 1. Total students
total_students = len(df)

# 2. Average marks
average_marks = df["G3"].mean()

# 3. Highest and lowest marks
highest_marks = df["G3"].max()
lowest_marks = df["G3"].min()

# 4. Pass and fail analysis
pass_marks = 10

passed_students = df[df["G3"] >= pass_marks]
failed_students = df[df["G3"] < pass_marks]

pass_count = len(passed_students)
fail_count = len(failed_students)

pass_percentage = (pass_count / total_students) * 100
fail_percentage = (fail_count / total_students) * 100

print("\n1. GENERAL PERFORMANCE")
print("Total students:", total_students)
print("Average final grade:", round(average_marks, 2))
print("Highest grade:", highest_marks)
print("Lowest grade:", lowest_marks)

print("\n2. PASS AND FAIL ANALYSIS")
print("Passed students:", pass_count)
print("Failed students:", fail_count)
print("Pass percentage:", round(pass_percentage, 2), "%")
print("Fail percentage:", round(fail_percentage, 2), "%")

# 5. Gender-wise performance
print("\n3. GENDER-WISE PERFORMANCE")
gender_analysis = df.groupby("sex")["G3"].mean()
print(gender_analysis.round(2))

# 6. Study-time-wise performance
print("\n4. STUDY-TIME-WISE PERFORMANCE")
study_analysis = df.groupby("studytime")["G3"].mean()
print(study_analysis.round(2))

# 7. Previous failures and final grades
print("\n5. PREVIOUS FAILURES AND FINAL GRADES")
failure_analysis = df.groupby("failures")["G3"].mean()
print(failure_analysis.round(2))

# 8. Grade statistics
print("\n6. FINAL GRADE STATISTICS")
print(df["G3"].describe().round(2))

# 9. Save analysis summary
summary = pd.DataFrame({
    "Metric": [
        "Total Students",
        "Average Final Grade",
        "Highest Grade",
        "Lowest Grade",
        "Passed Students",
        "Failed Students",
        "Pass Percentage",
        "Fail Percentage"
    ],
    "Value": [
        total_students,
        round(average_marks, 2),
        highest_marks,
        lowest_marks,
        pass_count,
        fail_count,
        round(pass_percentage, 2),
        round(fail_percentage, 2)
    ]
})

summary.to_csv("data/analysis_summary.csv", index=False)

print("\nAnalysis summary saved successfully!")
print("File: data/analysis_summary.csv")
