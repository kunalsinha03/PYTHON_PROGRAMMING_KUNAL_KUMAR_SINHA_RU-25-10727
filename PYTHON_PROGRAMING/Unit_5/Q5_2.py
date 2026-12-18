
# Name: Kunal Kumar Sinha
# Roll Number: RU-25-10727
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output directory
output_dir = os.path.dirname(os.path.abspath(__file__))

# Create student dataset
data = {
    'Name': ['Aman', 'Rahul', 'Ravi', 'Priya', 'Neha',
             'Karan', 'Simran', 'Mohit', 'Anjali', 'Arjun',
             'Vikas', 'Pooja', 'Rohan', 'Sneha', 'Manish',
             'Kavya', 'Aditya', 'Nisha', 'Varun', 'Isha'],

    'Python': [85, 90, 75, 95, 60, 70, 88, 55, 92, 80,
               65, 78, 82, 91, 72, 68, 89, 76, 84, 93],

    'Java': [80, 85, 70, 92, 65, 75, 90, 50, 88, 82,
             68, 79, 85, 94, 73, 66, 91, 78, 80, 95],

    'Maths': [90, 88, 80, 96, 55, 72, 85, 60, 94, 78,
              70, 82, 86, 90, 75, 69, 92, 80, 83, 97],

    'English': [75, 82, 78, 90, 60, 68, 85, 55, 92, 80,
                65, 77, 84, 88, 70, 72, 90, 79, 81, 94],

    'Science': [88, 92, 76, 94, 58, 74, 89, 52, 90, 85,
                67, 80, 87, 93, 75, 70, 91, 78, 86, 96]
}

df = pd.DataFrame(data)

# Calculate total and percentage
subjects = ['Python', 'Java', 'Maths', 'English', 'Science']

df['Total'] = df[subjects].sum(axis=1)
df['Percentage'] = df['Total'] / 5

# Assign grades
def grade(p):
    if p >= 90:
        return 'A'
    elif p >= 80:
        return 'B'
    elif p >= 70:
        return 'C'
    elif p >= 60:
        return 'D'
    else:
        return 'F'

df['Grade'] = df['Percentage'].apply(grade)

print("Student Performance:")
print(df)

# Subject averages
averages = df[subjects].mean()

print("\nSubject Averages:")
print(averages)

# Grade distribution
grades = df['Grade'].value_counts()

# 1. Bar Chart
plt.figure(figsize=(8, 5))
averages.plot(kind='bar', color='skyblue')

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend(["Average Marks"])
plt.grid(axis='y')

for i, value in enumerate(averages):
    plt.text(i, value + 1, round(value, 2), ha='center')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "bar_chart.png"), dpi=300)
plt.close()

# 2. Pie Chart
plt.figure(figsize=(7, 7))

plt.pie(
    grades,
    labels=grades.index,
    autopct='%1.1f%%',
    explode=[0.1 if i == 0 else 0 for i in range(len(grades))]
)

plt.title("Grade Distribution")
plt.legend(grades.index)
plt.savefig(os.path.join(output_dir, "pie_chart.png"), dpi=300)
plt.close()

# 3. Histogram
plt.figure(figsize=(8, 5))

plt.hist(df['Percentage'], bins=6, edgecolor='black')

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend(["Students"])
plt.grid(axis='y')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "histogram.png"), dpi=300)
plt.close()

print("\nThree charts saved successfully!")
print("Images saved at:", output_dir)
