import matplotlib.pyplot as plt

# Sample Dataset
gender = ['Male', 'Female']
students = [45, 55]

# Create Bar Chart
plt.figure(figsize=(6,4))
plt.bar(gender, students)

# Labels
plt.title("Distribution of Students by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Students")

# Display values on top of bars
for i, value in enumerate(students):
    plt.text(i, value + 1, str(value), ha='center')

plt.show()