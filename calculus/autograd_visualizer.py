import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.animation import FuncAnimation

x = np.linspace(-67,67,1000)

def y(x):
    return np.square(x)

def dy(x):
    return 2*x

def gd():
      neta  = 0.1
      gr = np.array([])
      x0 = 65.25

      while abs(x0) > 0.001:
        x0 = x0 - neta*dy(x0)
        gr = np.append(gr,x0)
      print(gr)
      return gr
      
def u_plot(frame):
   line, = plt.plot(x,y(x),color = "blue")
   scatter = plt.scatter(gd()[:frame],y(gd()[:frame]),color = "red")
   return line , scatter


udtading = FuncAnimation(
                         plt.gcf(),
                         u_plot,
                         frames = gd().shape[0]
                         )

plt.show()