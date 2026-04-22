import matplotlib.pyplot as plt
import numpy as np

xpoints = np.array([1, 2, 3, 4, 5])
ypoints = np.array([3, 8, 1, 10, 5])
plt.plot(xpoints, ypoints)

#add labels with markers
plt.plot(xpoints, ypoints, marker='o')

#add labels and titles
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Simple Line Graph")
plt.show()



Students= ["Alice", "Bob", "Charlie", "David", "Eve" ]
Scores= [85, 92, 78, 90, 88]
plt.bar(Students, Scores)
plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Scores")
plt.show()

Students = ["Alice", "Bob", "Charlie", "David", "Eve" ]
Scores = [85, 92, 78, 90, 88]       
plt.plot(Students, Scores)
plt.xlabel("Students")
plt.ylabel("Scores")    
plt.title("Student Scores")
plt.show()  

Students = ["Alice", "Bob", "Charlie", "David", "Eve" ]
Scores = [85, 92, 78, 90, 88]   
plt.scatter(Students, Scores)
plt.xlabel("Students")  
plt.ylabel("Scores")
plt.title("Student Scores")
plt.show()  

Students = ["Alice", "Bob", "Charlie", "David", "Eve" ]
Scores = [85, 92, 78, 90, 88]   
plt.pie(Scores, labels=Students)
plt.title("Student Scores")
plt.show()
