
import pandas as pd

# Load the original dataset
file_path = "data/student-mat.csv"

df = pd.read_csv(file_path, sep=";")

# Display basic dataset information
print("\nSTUDENT DATASET")
print("-------------------------")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())
