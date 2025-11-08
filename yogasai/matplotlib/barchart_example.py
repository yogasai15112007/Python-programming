import matplotlib.pyplot as plt

categories = ["Math", "science", "English", "History", "Geography"] # a-axis
scores = [88, 92, 80, 75, 85] # y-axis

plt.bar(categories, scores, color = "orange")
plt.xlabel("subjects")
plt.ylabel("scores")
plt.title("Exams scores by subjects")

plt.grid()
plt.show()