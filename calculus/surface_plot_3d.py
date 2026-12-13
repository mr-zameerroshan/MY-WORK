import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5,5,230)
                           
y = np.linspace(-5,5,230)

X,Y = np.meshgrid(x,y)

Z = (X**2 +  Y - 11)**2 + (X + Y**2 - 7)**2

ax = plt.axes(projection="3d")

surf = ax.plot_surface(X,Y,Z,cmap="plasma",alpha=.8)

ax.contour(X,Y,Z,cmap = "plasma")

df_dx= 2*X 

df_dy = 2*Y

z_emp = -np.ones_like(Z)

arr = ax.quiver(X,Y,Z,df_dx,df_dy,z_emp,length=.02,normalize=False,cmap="viridis",alpha=.1)

plt.colorbar(surf,ax=ax,location="right",pad=.2)

plt.show()

# ,fracton = .046