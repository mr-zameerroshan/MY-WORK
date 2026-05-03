import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.animation import FuncAnimation

x = np.linspace(1,67,100)

def y(x):
    return np.log(x)

def dy(x):
    if x != 0 :
     return 1 / x
    else:
     return 0

def gd():
      neta  = 0.001
      gr = np.array([])
      x0 = 65.25

      for _ in range(20):
       x0 = x0 - neta*y(x0)
       gr = np.append(gr,x0)
       return gr
      
def u_plot():
   line, = plt.plot(x,y(x),color = "blue")
   scatter, = plt.scatter(gd(),y(gd()),color = "red")
   return line , scatter


udtading = FuncAnimation(
                         plt.gcf(),
                         u_plot,
                         frames =20
                         )

