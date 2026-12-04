
import pandas as pd

# Load dataset
df = pd.read_csv("data/student-mat.csv", sep=";")

# Display numerical column statistics
print("\n========== NUMERICAL DATA ANALYSIS ==========")
print(df.describe())

# Display unique values in categorical columns
print("\n========== CATEGORICAL DATA ANALYSIS ==========")

categorical_columns = df.select_dtypes(include="object").columns

for column in categorical_columns:
    print("\n", column)
    print(df[column].value_counts())

# Check minimum and maximum values
print("\n========== MINIMUM AND MAXIMUM VALUES ==========")

for column in df.select_dtypes(include="number").columns:
    print(column, "Minimum:", df[column].min(),
          "Maximum:", df[column].max())

