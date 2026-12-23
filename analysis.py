import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv("students.csv")
print("=== Original Dataset ===")
print(df.head())

# 2. Identify missing values
print("\n=== Missing Values Before Cleaning ===")
print(df.isnull().sum())

# 3. Clean missing values using subject mean (NumPy/Pandas)
subjects = ["Math", "Physics", "CS"]
for col in subjects:
    df[col] = df[col].fillna(round(df[col].mean(), 2))

print("\n=== Missing Values After Cleaning ===")
print(df.isnull().sum())

# 4. Calculate Total, Average, and Grades
df["Total"] = df[subjects].sum(axis=1)
df["Average"] = np.round(df[subjects].mean(axis=1), 2)

def assign_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

df["Grade"] = df["Average"].apply(assign_grade)

# 5. Performance Insights Summary
print("\n=== Performance Insights ===")
print(f"Total Students Analyzed: {len(df)}")
print(f"Class Overall Average: {df['Average'].mean():.2f}")
top_student = df.loc[df["Average"].idxmax()]
low_student = df.loc[df["Average"].idxmin()]
print(f"Top Performer: {top_student['Name']} ({top_student['Average']} - Grade {top_student['Grade']})")
print(f"Needs Attention: {low_student['Name']} ({low_student['Average']} - Grade {low_student['Grade']})")
print("\nAverage Score by Subject:")
print(df[subjects].mean().round(2))
print("\nGrade Distribution:")
print(df["Grade"].value_counts())

# Save cleaned dataset
df.to_csv("cleaned_students.csv", index=False)

# 6. Visualization 1: Average Score per Student
plt.figure(figsize=(10, 5))
plt.bar(df["Name"], df["Average"], color="#4F46E5")
plt.axhline(df["Average"].mean(), color="red", linestyle="--", label=f"Class Avg ({df['Average'].mean():.1f})")
plt.title("Student Performance: Average Scores")
plt.xlabel("Student Name")
plt.ylabel("Average Score")
plt.ylim(0, 100)
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("student_averages.png")
plt.close()

# 7. Visualization 2: Subject-wise Average Comparison
plt.figure(figsize=(7, 5))
subject_means = df[subjects].mean()
plt.bar(subject_means.index, subject_means.values, color=["#0EA5E9", "#10B981", "#F59E0B"])
plt.title("Average Score by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("subject_comparison.png")
plt.close()

print("\nAnalysis complete! Charts saved as 'student_averages.png' and 'subject_comparison.png'.")
