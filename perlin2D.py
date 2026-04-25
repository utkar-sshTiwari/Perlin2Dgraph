import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from noise import pnoise1
from matplotlib.animation import FuncAnimation

#from mpl.ticker import MultipleLocator as ML
#from mpl.ticker import Scalar Formatoo


X = np.linspace(0 , 10, 500)



fig = plt.figure(figsize = (10 ,6))
grid = fig.add_gridspec(2, 3)


ax1 = fig.add_subplot(grid[0, 0])
ax2 = fig.add_subplot(grid[0, 1])
ax3 = fig.add_subplot(grid[0, 2])

ax4 = fig.add_subplot(grid[1, :])


O_1, = ax1.plot(X, np.zeros_like(X), color = 'blue')
O_2, = ax2.plot(X, np.zeros_like(X), color = 'green')
O_3, = ax3.plot(X, np.zeros_like(X), color = 'orange')

O_4, = ax4.plot(X, np.zeros_like(X), color = 'red', linewidth = 1.5)



ax1.set_title("Octave 1")
ax2.set_title("Octave 2")
ax3.set_title("Octave 3")
ax4.set_title("Combined")


axs = [ax1, ax2, ax3, ax4]

for ax in axs:
    ax.set_ylim(-1.5, 1.5)
    ax.spines['bottom'].set_position('zero')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

#ax.set_ylim(-1.5,1.5)
#ax.spines['top'].set_visible(False)
#ax.spines['right'].set_visible(False)

#ax.spines['bottom'].set_position('zero')



t = 0

def update(frame):
    global t
    t += 0.085


    O1 = []
    for i in X:
        o1 = (pnoise1(i + t))
        O1.append(o1)
    
    O2 = []
    for i in X:
        o2 = (0.5 * pnoise1(2 * i + t))
        O2.append(o2)

    O3 = []
    for i in X:
        o3 = (0.25 * pnoise1(4 * i +  t))
        O3.append(o3)

    O4 = []
    j = 0
    for i in X:
        o4  = O1[j] + O2[j] + O3[j]
        O4.append(o4)
        j = j + 1

    O_1.set_ydata(O1)
    O_2.set_ydata(O2)
    O_3.set_ydata(O3)

    O_4.set_ydata(O4)

    return O_1, O_2, O_3, O_4


ani = FuncAnimation(fig, update, interval=50)

plt.tight_layout()
plt.show()




