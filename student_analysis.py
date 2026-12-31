
import pandas as pd

# Student Data
data = {
    "Student": ["Rahul", "Priya", "Amit", "Sneha", "Rohan"],
    "Gender": ["Male", "Female", "Male", "Female", "Male"],
    "Marks": [85, 92, 65, 30, 78],
    "Attendance": [90, 95, 80, 70, 85],
    "Subject": ["Maths", "Science", "English", "Maths", "Science"]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display Student Data
print("Student Data:")
print(df)

# Average Marks
print("\nAverage Marks:")
print(df["Marks"].mean())

# Subject-wise Analysis
print("\nSubject-wise Average Marks:")
print(df.groupby("Subject")["Marks"].mean())

# Subject-wise Student Count
print("\nSubject-wise Student Count:")
print(df["Subject"].value_counts())

import matplotlib.pyplot as plt

# Subject-wise Average Marks
subject_marks = df.groupby("Subject")["Marks"].mean()

# Bar Chart
subject_marks.plot(kind="bar")

plt.title("Subject-wise Average Marks")
plt.xlabel("Subject")
plt.ylabel("Average Marks")

plt.show()

python
# Student-wise Marks Chart

plt.figure()

plt.bar(df["Student"], df["Marks"])

plt.title("Student-wise Marks")
plt.xlabel("Student Name")
plt.ylabel("Marks")

plt.show()

# Subject-wise Pie Chart

plt.figure()

subject_count = df["Subject"].value_counts()

plt.pie(subject_count, labels=subject_count.index, autopct="%1.1f%%")

plt.title("Subject-wise Student Distribution")

plt.show()
