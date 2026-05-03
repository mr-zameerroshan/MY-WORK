import numpy as np
import matplotlib.pyplot as plt

class eig_vis:
    
 def __init__(self,A):
  self.A =  np.array(A,dtype=float)
  eg_vec,eg_val = np.linalg.eig(self.A)
  self.eig_vec = eg_vec
  self.eig_val = eg_val
  

 def plotting(self):
  A =  self.A
  ev = self.eig_val
  evc = self.eig_vec
  e1 = ev[0]*evc
  e2 = ev[1]*evc

# #PLOTTING
  plt.style.use("dark_background")
  fig,ax = plt.subplots()
  
  vectors = [evc,e1,e2]
  text =["X","λ₁X","λ₂X"]
  colors = ["#FF3907","#8F00FF","#BF00FF"]
  #plotting matrix A
  ax.quiver(0,0,A[0][0],A[0][1], angles='xy', scale_units='xy', scale=1,color="#7DF9FF")
  ax.text(A[0][0], A[0][1]+.1,"A", fontsize=8, color='#00A8E8',va="center")

  #plotting eigen vector,eigen vector scaled with λ₁ and λ₂
  for v,t,c in zip(vectors ,text,colors):
   ax.quiver(0,0,v[0],v[1], angles='xy', scale_units='xy', scale=1,color = c )
   ax.text(v[0]+.1,  v[1]+.1,t, fontsize=8, color= "#00A8E8" ,ha="center")

#PLOTTING TRASFORMED GRID LINES

  lim = 5
  ticks = np.arange(-lim,lim+1,1)



#PLOTING TRANSFORMED VERTICAL GRID LINES
  for x in ticks:
    p1 = np.array([x,-lim])
    p2 = np.array([x,lim])
    q1 = A@p1
    q2 =A@p2
    ax.plot([q1[0],q2[0]],[q1[1],q2[1]],linestyle="--",color="green",alpha =.4)
 
#PLOTING TRANSFORMED HORIZONTAL GRID LINES
  for y in ticks:
    p1 = np.array([-lim,y])
    p2 = np.array([lim,y])
    q1 = A@p1
    q2 = A@p2
    ax.plot([q1[0],q2[0]],[q1[1],q2[1]],linestyle="--",color="blue",alpha=.4)
  ax.set_xlim(-77.5,77.5)
  ax.set_ylim(-147.5,147.5)
  ax.set_title("EIGEN VECTOR X",fontsize=8)
  ax.set_aspect("equal") 
 
  

    

 
  

  plt.grid(True,linestyle="--",color = "gray",alpha=.4)

  plt.suptitle("MATRIX TRANSFORMATION")

  plt.tight_layout()
  
  plt.show()

A = [[12,3.5],[13.5,16]]
obj = eig_vis(A)
obj.plotting()