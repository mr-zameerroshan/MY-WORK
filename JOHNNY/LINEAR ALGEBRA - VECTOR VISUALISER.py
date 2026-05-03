import numpy as np
import matplotlib.pyplot as plt

class VECTOR_2D:
    
 def __init__(self,x,y):
  self.x =  x
  self.y =  y

 def as_array(self):
  return np.array([self.x,self.y])
   
 def add_vs(self,other):
  result = self.as_array() + other.as_array()
  return VECTOR_2D(result[0],result[1])
 
 def sub_vs(self,other):
   result =  self.as_array() - other.as_array()
   return VECTOR_2D(result[0],result[1])
 
 def dot_pro_vs(self,other):
  result = np.dot(self.as_array() , other.as_array())
  return float(result)
 
 def cross_pro_vs(self,other):
  result = np.cross(self.as_array(),other.as_array())
  return float(result)

 def ang_bw_vs(self,other):
   mag = np.linalg.norm(self.as_array()) * np.linalg.norm(other.as_array())
   result = np.degrees(np.clip(self.dot_pro_vs(other)/mag,-1.0,1.0))
   return float(result)
     #np.clip()-->to set max and min limits (Here:if result is -5 it becomes -1
     #                                            if result is 6 it becomes 1)
       
 
 @staticmethod
 def plotting(v1,v2):
 
  vector_add = v1.add_vs(v2)
  vector_sub = v1.sub_vs(v2)

#LISTS FOR LOOP
  
  ve = [vector_add,vector_sub]
  text = ["u+v","u-v"]
  titles = ["VECTOR ADDITION VISUALISATION","VECTOR SUBTRACTION VISUALISATION"]
  


#PLOTTING
  plt.style.use("ggplot")
  fig,axs = plt.subplots(2)
  
  for ax,v,t,tt in zip(axs,ve,text,titles): 
   
   ax.plot([0,v.x],[0,v.y],color="black",linestyle="--")
   ax.quiver(0,0,v.x,v.y, angles='xy', scale_units='xy', scale=1,color="black")
   ax.text(v.x+.1, v.y+.1,t, fontsize=8, color='black')

   ax.annotate("",xy=(v1.x,v1.y),xytext=(0,0),arrowprops=dict(arrowstyle="->",color="red",lw=2),
                  xycoords='data',textcoords='data',ha="left",va="bottom")
   ax.text(v1.x+.1, v1.y+.3,"v1", fontsize=8, color='red')

   ax.annotate("",xy=(v2.x,v2.y),xytext=(0,0),arrowprops=dict(arrowstyle="->",color="blue",lw=2),
                  xycoords='data',textcoords='data',ha="left",va="bottom")
   ax.text(v2.x+.3, v2.y+.1,"v2", fontsize=8, color='blue')


   angle = v1.ang_bw_vs(v2)
   ax.text(0.5,0.5,f"Angle:{angle:.2f}°", fontsize=8, color='black')

   ax.set_title(tt,fontsize=8)
   ax.set_aspect("equal")
   ax.grid(True)
   ax.set_xlim(-4, 4)
   ax.set_ylim(-4, 4)

  

  plt.suptitle("VECTOR VISUALISER")

  plt.tight_layout()
  plt.show()
if __name__ == "__main__":
 v_a = VECTOR_2D(1,1.2)
 v_b = VECTOR_2D(1,1)

 VECTOR_2D.plotting(v_a,v_b)