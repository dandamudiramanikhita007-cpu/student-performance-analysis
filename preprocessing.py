
import pandas as pd

# Load original dataset
df = pd.read_csv("data/student-mat.csv", sep=";")

print("========== DATA CLEANING ==========")

original_rows = len(df)

# 1. Remove unnecessary spaces from text columns
text_columns = df.select_dtypes(include="object").columns

for column in text_columns:
    df[column] = df[column].str.strip()

print("\nUnnecessary spaces checked and cleaned.")

# 2. Check and remove duplicate records
duplicates = df.duplicated().sum()

print("\nDuplicate records found:", duplicates)

df = df.drop_duplicates()

print("Duplicate records removed:", duplicates)

# 3. Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

missing_count = df.isnull().sum().sum()

if missing_count == 0:
    print("\nNo missing values found. No filling required.")
else:
    print("\nMissing values require further investigation.")
    print("No values have been filled or deleted automatically.")

# 4. Check potential outliers
# Valid unusual values are retained.
print("\nPotential outlier records are retained.")
print("Reason: They may represent genuine student information.")

# 5. Save cleaned dataset
df.to_csv("data/cleaned_student_data.csv", index=False)

print("\n========== CLEANING SUMMARY ==========")
print("Original records:", original_rows)
print("Final records:", len(df))
print("Total columns:", len(df.columns))
print("Final missing values:", df.isnull().sum().sum())
print("Final duplicate records:", df.duplicated().sum())

print("\nCleaned dataset saved successfully!")
print("File: data/cleaned_student_data.csv")
