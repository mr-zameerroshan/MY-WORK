import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.axes_grid1 import make_axes_locatable
#from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(4,8,23)
                           
y = np.linspace(4,8,23)

X,Y = np.meshgrid(x,y)

Z = X**2 + Y**2

ax = plt.axes(projection="3d")

surf = ax.plot_surface(X,Y,Z,cmap="plasma")

ax.contour(X,Y,Z)

df_dx= 2*X 

df_dy = 2*Y

z_emp = -np.ones_like(Z)

arr = ax.quiver(X,Y,Z,df_dx,df_dy,z_emp,length=.02,normalize=False,cmap="viridis")

# plt.colorbar(surf,ax=ax,location="right",pad=.2)

# divider = make_axes_locatable(ax)
# cax = divider.append_axes("bottom",size="5%",pad=.2)
# plt.colorbar(arr,cax=cax)

plt.show()

# ,fracton = .046