import pandas as pd


df = pd.read_csv("students.csv", index_col="Name")


for col in df.columns:
    converted = pd.to_numeric(df[col], errors="coerce")
    if converted.notna().any():
        df[col] = converted

pass_fail = df.copy()
pass_fail = pass_fail.fillna(0)
student_average = pass_fail.mean(numeric_only=True, axis = 1)

subjects_average= df.mean(numeric_only=True)
num_columns = df.shape[1]

df = df.fillna(subjects_average)
PASS_MARK = 50
student_details = student_average.to_frame()
student_details["Status"] = student_details[0].apply(lambda x: "Pass" if x>=PASS_MARK else "Fail")

max_indices = df.idxmax()
max_indices = max_indices.to_frame(name = "Top Scorer")
max_indices["Score"] = [df.loc[student, subject] for subject, student in max_indices["Top Scorer"].items()]

print(subjects_average)
print(student_details)
print(max_indices)
