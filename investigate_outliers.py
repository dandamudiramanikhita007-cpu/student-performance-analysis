
import pandas as pd

# Load original dataset
df = pd.read_csv("data/student-mat.csv", sep=";")

# Columns to investigate
columns = ["age", "absences", "G1", "G2", "G3"]

print("\n========== OUTLIER INVESTIGATION ==========")

for column in columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print("\nColumn:", column)
    print("Q1:", Q1)
    print("Q3:", Q3)
    print("IQR:", IQR)
    print("Lower limit:", lower_limit)
    print("Upper limit:", upper_limit)
    print("Number of potential outliers:", len(outliers))

    if len(outliers) > 0:
        print("Potential outlier values:")
        print(outliers[column].tolist())

