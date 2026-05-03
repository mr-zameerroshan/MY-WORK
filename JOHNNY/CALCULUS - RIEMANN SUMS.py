import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as colors
from scipy.integrate import quad
a = 0
b = np.pi
n = 20
x= np.linspace(a,b,n + 1)
xc = np.linspace(a,b,200)
def y(x):
  return np.sin(x)

def dy(x):
  return np.abs(-np.cos(x))

fig,ax = plt.subplots(1,2)

#width of the each bin is dx
dx = (b-a) / n

#excluding the last x point since it is the right side of last bar
x_left = x[:-1]

#excluding the first x point since it is the left side of first bar
x_right = x[1:]

#excluding both first and last x point then evaluating mp so that the curve passes through or touches the mp
x_mid= (x_left + x_right) / 2

#COLOR MAPPING

#normalising the values 
norm = colors.Normalize(vmin=np.min(dy(x_mid)),vmax = np.max(dy(x_mid)))

#choosing the cmap 
cmap = cm.viridis

#applying cmap to y
cbar = cmap(norm(dy(x_mid)))

#numerical inmtegral
yn = dy

#scipy integral
y0 = []
for x in xc:
 res,err = quad(y,0,x)
 y0.append(res)

#lists for loop
funcs = [dy(xc),y0]
# align = ["edge","edge","center"]
ax = ax.flatten()
for a,fu in zip(ax,funcs):
  a.plot(xc,fu)
  a.bar(x_mid,height=dy(x_mid),width = dx,align="edge",alpha=.4,color=cbar)
  # a.fill_between(y(xc),y(r))




#CREATING A SCALE TO cbar

sm = cm.ScalarMappable(cmap=cmap,norm=norm)
sm.set_array([])
plt.colorbar(sm,ax=ax)




plt.show()