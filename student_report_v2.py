import pandas as pd

# Load dataset
df = pd.read_csv("students_data.csv")

print("\nRAW DATA")
print(df)

# Handle missing data if any
df = df.fillna(0)

# Add Pass / Fail Column
df["status"] = df["score"].apply(lambda x: "PASS" if x >= 50 else "FAIL")

# Calculate class statistics
average_score = df["score"].mean()
highest_score = df["score"].max()
lowest_score = df["score"].min()

top_student = df.loc[df["score"].idxmax()]

print("\n*** Top student's details ***\n",top_student)

print("\n--- CLASS SUMMARY ---")
print("Average Score:", average_score)
print("Highest Score:", highest_score)
print("Lowest Score:", lowest_score)
print("Top Student(s):", top_student['name'], (top_student['score']))

# Pass / Fail Count
pass_count = len(df[df["status"] == "PASS"])
fail_count = len(df[df["status"] == "FAIL"])

print("\nPass Count:", pass_count)
print("Fail Count:", fail_count)

# Sort students by score
sorted_df = df.sort_values(by="score", ascending=False)
print("\n--- SORTED STUDENTS ---")
print(sorted_df)

# Save processed results
df.to_csv("processed_students.csv", index=False)

with open("summary_report.txt", "w") as file:
    file.write("STUDENT PERFORMANCE SUMMARY\n")
    file.write("---------------------------------\n")
    file.write(f"Average Score: {average_score}\n")
    file.write(f"Highest Score: {highest_score}\n")
    file.write(f"Lowest Score: {lowest_score}\n")
    file.write(f"\nTop Student:\n {top_student['name']} -> {top_student['score']}")
    file.write(f"\nPass Count: {pass_count}\n")
    file.write(f"Fail Count: {fail_count}\n")

print("\nReport Saved Successfully!")
print("Generated Files: ")
print("- processed_students.csv ")
print("- summary_report.txt")
