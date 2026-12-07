import numpy as np
import matplotlib.pyplot as plt

class Mat_trans:
    
 def __init__(self,A):
  self.A =  np.array(A,dtype=float)
   

 def mat_mul(self,other):
  result = self.A @ other
  return result
 
 def mat_tra(self):
  result = self.A.T
  return result

 def mat_inv(self):
  if np.linalg.matrix_rank(self.A) == 2:
   result = np.linalg.inv(self.A)
   return result
  else:
    print('given matrix is non-invertible')
    return None
  
 def mat_adj(self):
  if self.A.shape == (2,2):
    return np.array([[self.A[1,1],-self.A[0,1]],
                    [-self.A[1,0],self.A[0,0]]])
  else:
   if np.linalg.matrix_rank(self.A) == 2:
     result = np.linalg.det(self.A)*np.linalg.inv(self.A).T
     return result
   else:
     print('given matrix is non-invertible')
     return None
  
 def plotting(self):
  A = self.A

  e1 = np.array([1,0])

  e2 = np.array([0,1])

#BEFORE VS AFTER TRANSFORMATION AREA

#A square of unit area before transformation
  square = np.array([[0,0],[1,0],[1,1],[0,1],[0,0]])

  def transf_area(M,shape):
   if M is not None:
    return (M @ shape.T).T
  
#1)After transformation area for matrix multiplication
  trans_sq_mul = transf_area(A,square)

#2)After transformation area for inverse(A)
  
  trans_sq_inv = transf_area(self.mat_inv(),square)
 
  
#3)After transformation area for adj(A)
  trans_adj_A = transf_area(self.mat_adj(),square)
 

#4)After transformation area for Transpose(A)
  trans_tra_A = transf_area(self.mat_tra(),square)




  #matrix transformations:-
  
  def mat_tf(M,v):
   if M is not None:
    return M@v
   
  #1)multiplication
  mat_mult_e1 = self.mat_mul(e1)
  mat_mult_e2 = self.mat_mul(e2)

  #2)Inverse

  mat_inv_e1 = mat_tf(self.mat_inv() , e1)
  mat_inv_e2 = mat_tf(self.mat_inv() , e2)
 
  

   #3)Adjoint
  
  mat_adj_e1 = mat_tf(self.mat_adj(),e1)
  mat_adj_e2 = mat_tf(self.mat_adj(),e2)
  

#4)Transpose
  mat_tra_e1  = mat_tf(self.mat_tra(),e1)
  mat_tra_e2  = mat_tf(self.mat_tra(),e2)

#LISTS FOR LOOP
  operations = [(mat_mult_e1,mat_mult_e2),(mat_inv_e1,mat_inv_e2),(mat_adj_e1,mat_adj_e2),(mat_tra_e1,mat_tra_e2)]

  trans = [trans_sq_mul,trans_sq_inv,trans_adj_A,trans_tra_A,trans_tra_A]

  text = [("Ae1","Ae2"),("A⁻¹e1","A⁻¹e2"),("adj(A)e1","adj(A)e2"),("Aᵀe1","Aᵀe2")]

  titles = ["ON MATRIX MULTIPLICATION","ON MATRIX INVERSION","ON MATRIX ADJUCANT","ON MATRIX TRANSPOSITION"]


#PLOTTING
  plt.style.use("ggplot")
  fig,axs = plt.subplots(2,2)

  axes = axs.flatten()

#loop to plot transformd vector A and to plot unit square before and after transformation

  for ax,(o1,o2),(t1,t2),tr,tt in zip(axes,operations,text,trans,titles):
    if o1 is not None:
     ax.plot([0,o1[0]],[0,o1[1]],color="red",linestyle="--")
     ax.annotate("",xy=(o1[0],o1[1]),xytext=(0,0),arrowprops=dict(arrowstyle="->",color="black",lw=2),
                  xycoords='data',textcoords='data',ha="left",va="bottom")
     ax.text(o1[0]+.1, o1[1]+.1,t1, fontsize=8, color='red')

     ax.plot([0,o2[0]],[0,o2[1]],color="black",linestyle="--")
     ax.annotate("",xy=(o2[0],o2[1]),xytext=(0,0),arrowprops=dict(arrowstyle="->",color="black",lw=2),
                  xycoords='data',textcoords='data',ha="left",va="bottom")
     ax.text(o2[0]+.1, o2[1]+.1,t1, fontsize=8, color='black')

 #basis vectors
    ax.quiver(0,0,e1[0],e1[1], angles='xy', scale_units='xy', scale=1,color="blue",label ="e1")
    ax.text(e1[0], e1[1]+.1,"e1", fontsize=8, color='red',va="center")

    ax.quiver(0,0,e2[0],e2[1], angles='xy', scale_units='xy', scale=1,color="red",label="e2")
    ax.text(e2[0], e2[1]+.1,"e2", fontsize=8, color='black',ha="center")



  #unit square before and after transformation
    ax.plot(square[:,0],square[:,1],color="black",linestyle = ":")
    ax.fill(square[:,0],square[:,1],color="black",alpha=.1)
    if tr is not None:
     ax.plot(tr[:,0],tr[:,1],color="purple")
     ax.fill(tr[:,0],tr[:,1],color="purple",alpha=.4)

 #customising plot appearance
    ax.set_title(tt,fontsize=8)
    ax.set_aspect("equal")
    ax.grid(True)
    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)


  plt.suptitle("MATRIX TRANSFORMATION")

  plt.tight_layout()
  plt.legend
  plt.show()

A = [[1,1.2],[0.5,1]]
obj = Mat_trans(A)
obj.plotting()