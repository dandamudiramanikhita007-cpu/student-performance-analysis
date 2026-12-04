
import pandas as pd

df = pd.read_csv("data/student-mat.csv", sep=";")

print("\n========== STUDENTS WITH AGE 22 ==========")
print(df[df["age"] == 22][["age", "studytime", "absences", "G1", "G2", "G3"]])

print("\n========== STUDENTS WITH HIGH ABSENCES ==========")
print(df[df["absences"] > 20][["age", "studytime", "absences", "G1", "G2", "G3"]])

print("\n========== STUDENTS WITH G2 = 0 ==========")
print(df[df["G2"] == 0][["age", "absences", "G1", "G2", "G3"]])

print("\n========== STUDENTS WITH G3 = 0 ==========")
print(df[df["G3"] == 0][["age", "absences", "G1", "G2", "G3"]])
