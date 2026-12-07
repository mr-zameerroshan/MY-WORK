import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from matplotlib.animation import FuncAnimation
import pandas as pd

ax,fig = plt.subplot_mosaic([["left"],["right"]])

outcomes = [0,1] # [no,yes]
evidence = ["sunny","rainy","snowy"]

def df():
 badminton = pd.DataFrame(
             {
              "playono":np.random.choice(outcomes,size=66,replace=True),
              "weather":np.random.choice(evidence,size=66,replace=True)
              }
             )
 return badminton

dfi = df()

x = dfi["playono"]



# def IG(s):#s is data
#  for we in s:
#   Ha = np.sum(entropy(p(we)))
#  ig = entropy(p(s)) - Ha
#  return ig

class comm:
 def __init__(self,S):
    self.S = S

 def p(x):
  Counts = np.unique_counts(x)
  p = Counts.counts / x.shape[0]
  return p

   

class Node:
    def __init__(self,val,left=None,right=None):
        self.val = val
        self.left = left
        self.right = right
        
# root = Node("A",
#                Node("B",
#                          Node("D"),Node("E")),
#                Node("C",
#                          Node("F"),Node("E"))
#              )

class infogain(comm):
   ig = np.array([])
   
   def __init__(self,slft=None,srght=None):
      self.slft = slft
      self.srght = srght

      #calling the method whenvr clss is instanttd
      self.ig_()

   def __call__(self):
      return super().__call__(self.slft,self.srght)

   def ig_(self):
     infogain.ig =  np.append(infogain.ig,(self.H(self.p(self.S)) - (np.sum(self.slft)*self.H(self.slft) + np.sum(self.srght)*self.H(self.slft))/np.sum(self.S)))
      
   def H(self,p):
    Hi = -np.sum(p*np.log(p))
    return Hi

   #returns the final t we want
   def tstar(self):
    t = np.argmax(infogain.ig)
    return t
   
   
def child(x):
#    p = pd.DataFrame({"p_srs":p(x)})
#    p["P_srtd"] = np.sort(p["p_srs"])
   p = comm.p(x)
   p_srtd = np.sort(p)
   t = np.array([])
   ig_objs = np.array([])
   for it,i,j in enumerate(p_srtd):
      t = np.append(t,np.mean(i,j))
      sl = [p<t[it]]
      sr = [p>=t[it]]
      ig_objs = np.append(ig_objs,infogain(slft=sl,srght=sr))

   #creating an object 
   obj = infogain()

   #accessing the index of most informative threshold
   t_star = obj.tstar()

   #fetching the object from 
   chidl = ig_objs[t_star]

   #invoking the call method over the pobj_fetched to get lft,rght list
   childi = chidl()

   root = Node(
                  val=t[t_star],
                  left=chidl[0],
                  right=childi[1]
   )

   return root

def school(prev_child=None):

   if prev_child == None:
     prev_child = child()
     return prev_child
     #current_child = prev_child

   else:
      current_child = root.
   
 
    
        
def layout_o_tree(node,x=0,y=0,dx=4,pos=None):

    if pos == None: #this ensures pos={} only once
        pos = {}
    
    pos[node] = (x,-y)

    if node.left: # if node.left != None -> recursevily grows towards left branch1
        layout_o_tree(node=node.left,x=x-dx,y=y-dx,dx=dx/2,pos=pos)
    
    if node.right:
        layout_o_tree(node=node.right,x=x+dx,y=y-dx,dx=dx/2,pos=pos)
    
    return pos

txts  = []
elips = []

def draw_elivess(frame,root=root):

    pos = layout_o_tree(root)
    
    node,(x,y) = pos.items()

    elipse = Ellipse(
                      (x,y)[:frame], #centre o' elips
                      width = 4.5,
                      height= 1.64,
                      facecolor="lightblue",
                      edgecolor="black"
                      )

    elps, = ax["left"].add_patch(elipse)
    

    fontsize  = 12

    target_width = 4.15
    target_height = 0.58

    node_val =  node.val[frame]

    if node.left:
     txt, = ax["left"].annotate(
                text = node_val, #text
                xy = node.left[frame], # arrow head
                xytext = (x,y), #text pos
                arrowprops=dict(arrowstyle='fancy',color='red',lw=2,
                             shrinkA = 2.25,shrinkB = 2.25,connectionstyle='arc3,rad=0.2'),
                fontsize=12,color='blue',ha='center',va='bottom'
                )
     
    if node.right:
     txt, = ax["left"].annotate(
                text = node_val, #text
                xy = node.right[frame], # arrow head
                xytext = (x,y), #text pos
                arrowprops=dict(arrowstyle='fancy',color='red',lw=2,
                             shrinkA = 2.25,shrinkB = 2.25,connectionstyle='arc3,rad=0.2'),
                fontsize=12,color='blue',ha='center',va='bottom'
                      )
    
    if node.left == None and node.right == None:
     
     txt, =  ax["left"].text(
            x[frame], y[frame], node_val,
                ha='center', va='center', fontsize=10
            )
    
    fig.canvas.draw()
    
    n = -1

    while True:
       renderer = fig.canvas.get_renderer()
       bbox = txt.get_window_extent(renderer=renderer)
       inv = ax.transData.inverted()
       
       p1 = inv.transform((bbox.x0,bbox.y0))
       p2 = inv.transform((bbox.x1,bbox.y1))

       width_axes = p2[0]  - p1[0]

       height_axes = p2[0]  - p1[0]

       if width_axes <= target_width and height_axes <= target_height:
          break
       
       elif width_axes > target_width:
          node_val = "node_val[n]\n" + node_val[n+1:]
          n -= 1

       else:
          fontsize -= 1
          txt.set_fontsize(fontsize)

       fig.canvas.draw()

    txts.append(txt)
    elips.append(elps)
    
    return txts,elips

updating = FuncAnimation(
                         draw_elivess,
                         frames = len(root)
                        )

ax["right"].plot(infogain.H(comm.p()),comm.p())

plt.show()