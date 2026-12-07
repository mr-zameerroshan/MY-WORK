import numpy as np
import matplotlib.pyplot as plt
#import seaborn as sns
A = np.array([[3,6],[2,4]])

B = np.array([[7,-18],[-12,14]])

sum_ = A + B

product = A*B

mat_mult = A@B

mat_mult_2 = A.dot(B)

operations = [A,B,sum_,product,mat_mult,mat_mult_2]

titles = ["MATRIX A","MATRIX B","SUM OF MATRIX A AND B","PRODUCT OF MATRIX A AND B",
              "MATRIX MULTIPLICATION OF MATRIX A AND B","MATRIX MULTIPLICATION OF MATRIX A AND B"]

plt.style.use("ggplot")
fig,axs = plt.subplots(3,2,figsize=(7,10))

axes = axs.flatten()

#loop to plot resultant vector 
for ax,o,t in zip(axes,operations,titles):

 ax.plot([0,o[0][0]],[0,o[0][1]],color="black",linestyle="--")
 ax.annotate("",xy=(o[0][0],o[0][1]),xytext=(0,0),arrowprops=dict(arrowstyle="->",color="black",lw=2),
                  xycoords='data',textcoords='data')
 ax.set_title(t,fontsize=8)
 ax.set_aspect("equal")
 ax.grid(True)
 ax.set_xlim(-25, 25)
 ax.set_ylim(-25, 25)

#loop to plot initial vectors
for i,ax in enumerate(axes):
 if i == 0 or i == 1:
      continue
 else:
  ax.quiver(0,0,A[0][0],A[0][1], angles='xy', scale_units='xy', scale=1,color="blue")
  ax.quiver(0,0,B[0][0],B[0][1], angles='xy', scale_units='xy', scale=1,color="red")
    
    
    
#CHAT GPT'S VERSION OF SINGLE LOOP REPLACEMENT


# Loop over each subplot
for ax, M, t in zip(axes, operations, titles):

    # Draw dashed line representing first row as vector
    ax.plot([0, M[0][0]], [0, M[0][1]], linestyle="--", color="black")

    # Add arrow head
    ax.annotate(
        "",
        xy=(M[0][0], M[0][1]),
        xytext=(0, 0),
        arrowprops=dict(arrowstyle="->", color="black", lw=2)
    )

    # Add original vectors A and B except for first 2 plots
    if t not in ["Matrix A", "Matrix B"]:
        # Vector A
        ax.annotate(
            "",
            xy=(A[0][0], A[0][1]),
            xytext=(0, 0),
            arrowprops=dict(arrowstyle="->", color="blue", lw=1.5)
        )
        ax.annotate(
            "",
            xy=(B[0][0], B[0][1]),
            xytext=(0, 0),
            arrowprops=dict(arrowstyle="->", color="red", lw=1.5)
        )

    ax.set_title(t, fontsize=9)
    ax.set_aspect("equal")
    ax.grid(True)
    ax.set_xlim(-25, 25)
    ax.set_ylim(-25, 25)

plt.tight_layout()
plt.show()
