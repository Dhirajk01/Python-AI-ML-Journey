import numpy as np

# create dataset
marks = np.array([
    [80,75,90],
    [60,65,70],
    [95,85,92],
    [45,50,55],
    [70,80,75],
    [30,40,35]
])

stu_avg_marks = np.mean(marks,axis = 1)
print(stu_avg_marks)

sub_avg_marks = np.mean(marks, axis = 0)
print(sub_avg_marks)

highest_avg_stu_index = np.argmax(stu_avg_marks)
print("Topper average:", stu_avg_marks[highest_avg_stu_index])

print("student with avg >= 60 ",stu_avg_marks[stu_avg_marks >= 60])

print("Min Marks =",np.min(marks))
print("Max Marks =",np.max(marks))

min_marks = np.min(marks,axis = 0)
max_marks = np.max(marks,axis = 0)

normalized = (marks - min_marks) / (max_marks - min_marks)
print(np.round(normalized,2))

print(np.random.randint(1,100,(5,3)))