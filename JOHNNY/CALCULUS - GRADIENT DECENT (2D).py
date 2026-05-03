import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.colors as colors

#loading a dataset to work on
penguin = sns.load_dataset("penguins").dropna()

#
x = penguin["flipper_length_mm"]
y = penguin["body_mass_g"]

#creating a meshg
X,Y = np.meshgrid(x,y)

Z = X**2 + Y**2 + 3*X*Y

ax = plt.axes(projection = "3d")

surf = ax.plot_surface(

                       X,
                       Y,
                       Z,
                       cmap = "plasma"
                       
                       )

countr = ax.contour(

                    X,
                    Y,
                    Z
                    
                    )

df_dx = 2*X + 3*Y

df_dy = 2*Y + 3*X

df_dz = -np.ones_like(Z)

grad_magn = np.sqrt(df_dx**2 + df_dy**2 + df_dz**2)

norm = plt.Normalize(grad_magn.min(),grad_magn.max())
color_s = plt.cm.viridis(norm(grad_magn))
color_s = color_s.reshape(-1,4)

vect = ax.quiver(

          X,
          Y,
          Z,
          -df_dx,
          -df_dy,
          -df_dz,
          length=.02,
          normalize=True,
          colors = color_s
          
          )

plt.colorbar(surf,ax=ax,shrink = 0.6,label = "f(x,y)")
plt.colorbar(vect,ax=ax,shrink = 0.6,label = "|f(x)|")


plt.show()


