import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from matplotlib.animation import FuncAnimation
import pandas as pd

ax,fig = plt.subplot_mosaic(["left"],["right"])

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

def entropy(p):
 H = -np.sum(p*np.log(p))
 return H

def IG(s):#s is data
 for we in s:
  Ha = np.sum(entropy(p(we)))
 ig = entropy(p(s)) - Ha
 return ig

def p(x=df()):
 counts = np.unique_counts(x)
 if counts is isinstance(np.array):
  for c in counts:
   p = c/x.shape[0]
  else:
   p = counts/x.shape[0]
 return p

class Node:
    def __init__(self,val,left=None,right=None):
        self.val = val
        self.left = left
        self.right = right
        
root = Node("A",
               Node("B",
                         Node("D"),Node("E")),
               Node("C",
                         Node("F"),Node("E"))
             )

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

ax["right"].plot(entropy(p()),p())

plt.show()