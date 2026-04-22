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

#show grid
plt.grid()
#display the graph
plt.show()