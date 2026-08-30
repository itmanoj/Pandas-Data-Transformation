import pandas as pd

# df = pd.read_csv("NYC_Jobs.csv")
# print(len(df))   # total rows
# print(df.shape)  # (rows, columns)


# 1. CSV load karna
df = pd.read_csv("NYC_Jobs.csv")

# 2. Columns clean karna (spaces ko underscore se replace, lowercase)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# 3. Missing values handle karna
df = df.fillna({"salary_range_from": 0, "salary_range_to": 0})

# 4. New column create karna (average salary)
df["avg_salary"] = (df["salary_range_from"] + df["salary_range_to"]) / 2

# 5. Filter karna (sirf Full-Time jobs)
df_fulltime = df[df["full-time/part-time_indicator"].str.contains("F", na=False)]

# 6. Group by (agency wise average salary)
agency_salary = df_fulltime.groupby("agency")["avg_salary"].mean().reset_index()

# 7. Output save karna
agency_salary.to_csv("agency_salary_summary.csv", index=False)

print("✅ Transformation complete! File saved as agency_salary_summary.csv")



# matplotlib

# import matplotlib.pyplot as plt

# plt.figure(figsize=(10,6))
# plt.bar(agency_salary["agency"], agency_salary["avg_salary"])
# plt.xticks(rotation=90)
# plt.title("Agency Wise Average Salary (Full-Time Jobs)")
# plt.xlabel("Agency")
# plt.ylabel("Average Salary")
# plt.tight_layout()
# plt.show()

# plt.savefig("NYC_Job data")