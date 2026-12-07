# # # import numpy as np
# # # import matplotlib.pyplot as plt
# # # from matplotlib.animation import FuncAnimation
# # # from matplotlib.patches import Ellipse 
# # # # # import seaborn as sns
# # # # arr = np.array([[0,2,3],[2,0,4],[3,4,0]])
# # # # # emparr = np.array([[],[]])

# # # # # x = np.array([1,2,3])

# # # # # y = np.array([4,5,6])
 
# # # # # z = x[0]- x
# # # # # br = x[1] - x
# # # # # ls = []
# # # # # ls.append(z)
# # # # # ls.append(br)
# # # # # emparr = np.array(ls)
# # # # # print(emparr)
# # # # print(arr)
# # # # # print(np.unravel_index(np.argmax(bruh,axis=1),bruh.shape)) 

# # # # #fltering out 0 for argmin
# # # # #condition
# # # # mask = arr > 0

# # # # #coordinates of masked elements
# # # # coords = np.argwhere(mask)

# # # # #values after filteraton
# # # # values = arr[mask]


# # # # #index of the min the in masked array i,e.values
# # # # min_idx_wrt_values = np.argmin(values)

# # # # #mapping back to the coordinates of min value w.r.to og array
# # # # og_arr_min_idx = coords[min_idx_wrt_values]

# # # # # print(og_arr_min_idx)
# # # # r = og_arr_min_idx[0]
# # # # for i in range(arr.shape[1]):
# # # #     arr[r][i] = np.min([arr[r][i],arr[r+1][i]])
# # # #     while i != (arr.shape - 2):
# # # #      arr[r+i+1][i] = arr[r+i+2][i]

# # # # listd = [(1,2),((12,34),2),((12,45,7),(8,9))]

# # # # def unpack_all(obj):
# # # #     if isinstance(obj, (list, tuple)):
# # # #         for item in obj:
# # # #             yield from unpack_all(item)
# # # #     else:
# # # #         yield obj

# # # # fig,ax = plt.subplots()

# # # # dps = np.empty((0,2))

# # # # def y(x):
# # # #     global dps
# # # #     yi = -x**2
# # # #     point = np.column_stack((x,yi))
# # # #     dps = np.vstack((dps,point))
    
# # # # def data_n_call():
# # # #      x = np.linspace(10,449,7)
# # # #      print(x)
# # # #      y(x)

# # # # data_n_call()

# # # # bboxs = []

# # # # def plot(frame):
# # # #   box, = ax.annotate(
# # # #     "bbox",
# # # #     xy=(dps[frame+1,0],dps[frame+1,1]),
# # # #     xytext=(dps[frame,0],dps[frame,1]),
# # # #     shrinkA=.5,
# # # #     shrinkB=.5,
# # # #     bbox = dict(boxstyle = "round",pad='0.3',facecolor='yellow',alpha=0.3)
# # # # )
# # # #   bboxs.append(box)
# # # #   return bboxs

  
# # # # updating = FuncAnimation(
# # # #                          fig,
# # # #                          plot,
# # # #                          frames = np.shape(dps)[0]-1
# # # #                          )

# # # # # ax.set_xlim(np.min(dps[:,0]), np.max(dps[:,0]))
# # # # # ax.set_ylim(np.min(dps[:,1]), np.max(dps[:,1]))
 

# # # # plt.show()

# # # # fig, ax = plt.subplots(figsize=(5, 3))

# # # # class Node:
# # # #     def __init__(self,val,*args):
# # # #         self.val = val
# # # #         self.arg = args
        
# # # # root = Node("Aijogjsghgojggugsusuj",Node("Battayilu kg 6000rs"),Node("D"),Node("E"),Node("C",
# # # #                          Node("F"),Node("E")) )
             

# # # # class TreeLayout:
# # # #     def __init__(self, dx=1.0, dy=1.0):
# # # #         self.dx = dx  # horizontal spacing between siblings
# # # #         self.dy = dy  # vertical spacing between levels
# # # #         self.positions = {}

# # # #     def layout(self, node, x=0, y=0):
# # # #         self.positions = {}
# # # #         self._layout(node, x, y)
# # # #         return self.positions

# # # #     def _layout(self, node, x, y):
# # # #         if not hasattr(node, 'arg') or not node.arg:
# # # #             # Leaf node
# # # #             self.positions[node] = (x, -y)
# # # #             return x, x  # left and right extent are the same

# # # #         # Collect extents from children
# # # #         extents = []
# # # #         current_x = x
# # # #         for child in node.arg:
# # # #             if child:
# # # #                 left, right = self._layout(child, current_x, y + self.dy)
# # # #                 extents.append((left, right))
# # # #                 current_x = right + self.dx  # Move right for next sibling

# # # #         if not extents:
# # # #             self.positions[node] = (x, -y)
# # # #             return x, x

# # # #         # Find the overall left and right
# # # #         total_left = min(e[0] for e in extents)
# # # #         total_right = max(e[1] for e in extents)

# # # #         # Center the parent above the children
# # # #         parent_x = (total_left + total_right) / 2
# # # #         self.positions[node] = (parent_x, -y)

# # # #         return total_left, total_right

# # # # # Usage: layout = TreeLayout(dx=2, dy=1)
# # # # # pos = layout.layout(root)

# # # # def layout_o_tree(node, x=0, y=0, dx=4, pos=None):
# # # #     # Fallback to advanced layout
# # # #     layout = TreeLayout(dx=dx, dy=dx)  # Using dx for both for simplicity
# # # #     return layout.layout(node, x, y)

# # # # def fit_text_in_ellipse(ax, text, center_x, center_y, ellipse_width, ellipse_height, initial_fontsize=12):
# # # #     """
# # # #     Fit text inside ellipse by prioritizing multi-line wrapping over font reduction.
# # # #     """
# # # #     import textwrap

# # # #     fontsize = initial_fontsize
# # # #     max_width = ellipse_width * 0.9
# # # #     max_height = ellipse_height * 0.9
# # # #     min_fontsize = 8

# # # #     def try_fit(wrapped_text, fs):
# # # #         txt = ax.text(center_x, center_y, wrapped_text, ha='center', va='center', fontsize=fs)
# # # #         fig.canvas.draw()
# # # #         bbox = txt.get_window_extent(renderer=fig.canvas.get_renderer())
# # # #         inv = ax.transData.inverted()
# # # #         p1 = inv.transform((bbox.x0, bbox.y0))
# # # #         p2 = inv.transform((bbox.x1, bbox.y1))
# # # #         width_data = p2[0] - p1[0] 
# # # #         height_data = p2[1] - p1[1]
# # # #         if width_data <= max_width and height_data <= max_height:
# # # #             return txt
# # # #         txt.remove()
# # # #         return None

# # # #     # Try increasing lines at current font size
# # # #     for num_lines in range(1, 6):
# # # #         if num_lines == 1:
# # # #             wrapped_text = text
# # # #         else:
# # # #             avg_chars = max(1, len(text) // num_lines + 1)
# # # #             wrapped_text = '\n'.join(textwrap.wrap(text, width=avg_chars))
# # # #         txt = try_fit(wrapped_text, fontsize)
# # # #         if txt:
# # # #             return txt

# # # #     # If not, reduce font size and try again
# # # #     while fontsize > min_fontsize:
# # # #         fontsize -= 1
# # # #         for num_lines in range(1, 6):
# # # #             if num_lines == 1:
# # # #                 wrapped_text = text
# # # #             else:
# # # #                 avg_chars = max(1, len(text) // num_lines + 1)
# # # #                 wrapped_text = '\n'.join(textwrap.wrap(text, width=avg_chars))
# # # #             txt = try_fit(wrapped_text, fontsize)
# # # #             if txt:
# # # #                 return txt

# # # #     # Fallback: force fit at min font, single line
# # # #     return ax.text(center_x, center_y, text, ha='center', va='center', fontsize=min_fontsize)

# # # # txts = []
# # # # elips = []

# # # # def draw_elivess(frame):
# # # #     global txts, elips
# # # #     # Clear previous artists
# # # #     for txt in txts:
# # # #         txt.remove()
# # # #     for elp in elips:
# # # #         elp.remove()
# # # #     txts = []
# # # #     elips = []

# # # #     # Draw edges for visible nodes
# # # #     for parent, child in edges:
# # # #         if node_order[parent] <= frame and node_order[child] <= frame:
# # # #             x1, y1 = pos[parent]
# # # #             x2, y2 = pos[child]
# # # #             line, = ax.plot([x1, x2], [y1, y2], color='gray', linewidth=1)
# # # #             elips.append(line)

# # # #     # Draw nodes up to current frame
# # # #     for i in range(min(frame + 1, len(nodes))):
# # # #         node = nodes[i]
# # # #         x, y = pos[node]

# # # #         ellipse = Ellipse(
# # # #             (x, y),
# # # #             width=1.5,
# # # #             height=0.8,
# # # #             facecolor="lightblue",
# # # #             edgecolor="black"
# # # #         )
# # # #         elp = ax.add_patch(ellipse)
# # # #         elips.append(elp)

# # # #         txt = fit_text_in_ellipse(ax, str(node.val), x, y, 1.5, 0.8, initial_fontsize=10)
# # # #         txts.append(txt)

# # # #     return txts + elips

# # # # def bfs_nodes(root_node):
# # # #     queue = [root_node]
# # # #     order = []
# # # #     while queue:
# # # #         node = queue.pop(0)
# # # #         order.append(node)
# # # #         for child in node.arg:
# # # #             if child:
# # # #                 queue.append(child)
# # # #     return order

# # # # # Compute tree layout once and set axis limits
# # # # layout = TreeLayout(dx=2, dy=1)
# # # # pos = layout.layout(root)
# # # # nodes = bfs_nodes(root)
# # # # node_order = {node: idx for idx, node in enumerate(nodes)}

# # # # # Create parent-child edge list
# # # # edges = []
# # # # for node in nodes:
# # # #     for child in node.arg:
# # # #         if child:
# # # #             edges.append((node, child))

# # # # x_vals = [p[0] for p in pos.values()]
# # # # y_vals = [p[1] for p in pos.values()]
# # # # node_width = 1.5
# # # # node_height = 0.8
# # # # margin_x = node_width / 2 + 2.0
# # # # margin_y = node_height / 2 + 2.0
# # # # ax.set_xlim(min(x_vals) - margin_x, max(x_vals) + margin_x)
# # # # ax.set_ylim(min(y_vals) - margin_y, max(y_vals) + margin_y)
# # # # ax.set_aspect('equal')
# # # # ax.margins(x=0.15, y=0.15)
# # # # ax.axis('off')

# # # # # Set frames to number of nodes
# # # # num_frames = len(nodes)

# # # # updating = FuncAnimation(
# # # #     fig=fig,
# # # #     func=draw_elivess,
# # # #     frames=num_frames,
# # # #     interval=500,  # ms per frame
# # # #     repeat=False
# # # # )

# # # # plt.show()

# # # #Original buggy code for reference (with minimal fixes to make it work):
# # # import numpy as np
# # # import matplotlib.pyplot as plt
# # # from matplotlib.animation import FuncAnimation
# # # from matplotlib.patches import Ellipse 

# # # fig, ax = plt.subplots()  # Fixed: changed from subplot_mosaic
# # # class Node:
# # #     def __init__(self,val,*args):
# # #         self.val = val
# # #         self.arg = args
# # # root = Node("A",Node("B"),Node("D"),Node("E"),Node("C",
# # #                          Node("F"),Node("E")) )
# # # def layout_o_tree(node,x=0,y=0,dx=4,pos=None):
# # #     if pos == None: #this ensures pos={} only once
# # #         pos = {}
# # #     pos[node] = [x,-y]
# # #      # if node.arg != None -> recursevily grows branches
# # #     for i,child in enumerate(node.arg):
# # #         if child:
# # #          layout_o_tree(node=child,x=x-dx*(i-len(node.arg)//2),y=y-dx,pos=pos)
# # #     return pos
# # # txts  = []
# # # elips = []
# # # def draw_elivess(frame):  # Fixed: removed root=root
# # #     pos = layout_o_tree(root)
# # #     nodes = list(pos.keys())
# # #     node = nodes[frame]  # Fixed: select node by frame
# # #     print(pos.values())

# # #     x = [v[0] for v in pos.values()]  
# # #     y = [v[1] for v in pos.values()]  

# # #     elipse = Ellipse(
# # #                       (x[frame], y[frame]),  # Fixed: no [frame]
# # #                       width = 1.0,
# # #                       height= 0.5,
# # #                       facecolor="lightblue",
# # #                       edgecolor="black"
# # #                       )
# # #     elps = ax.add_patch(elipse)  # Fixed: ax instead of ax["left"]
# # #     fontsize  = 8
# # #     target_width = 0.8
# # #     target_height = 0.35
# # #     node_val = str(node.val)  # Fixed: no [frame]
# # #     if node.arg:  # Fixed: removed == None
# # #      txt = ax.annotate(  # Fixed: ax instead of ax["left"]
# # #                 text = node_val, #text
# # #                 xy = (x[frame], y[frame]),  # Fixed: no [frame+1]
# # #                 xytext = (x[frame+1], y[frame+1]),  # Fixed: no [frame]
# # #                 arrowprops=dict(arrowstyle='->', color='red', lw=1.5,
# # #                              shrinkA = 0.5, shrinkB = 0.5, connectionstyle='arc3,rad=0.1'),
# # #                 fontsize=8, color='blue', ha='center', va='bottom'
# # #                 )
# # #     if not node.arg:  # Fixed: changed == None to not
# # #      txt =  ax.text(  # Fixed: ax instead of ax["left"]
# # #             x[frame], y[frame], node_val,  # Fixed: no [frame]
# # #                 ha='center', va='center', fontsize=10
# # #             )
# # #     fig.canvas.draw()
# # #     n = -1
# # #     while True:
# # #        renderer = fig.canvas.get_renderer()
# # #        bbox = txt.get_window_extent(renderer=renderer)
# # #        inv = ax.transData.inverted()
# # #        p1 = inv.transform((bbox.x0,bbox.y0))
# # #        p2 = inv.transform((bbox.x1,bbox.y1))
# # #        width_axes = p2[0]  - p1[0]
# # #        height_axes = p2[1]  - p1[1]  # Fixed: p2[1] - p1[1]
# # #        if width_axes <= target_width and height_axes <= target_height:
# # #           break
# # #        elif width_axes > target_width:
# # #           node_val = node_val[:n] + "\n" + node_val[n:]  # Fixed: proper wrapping
# # #           n -= 1
# # #        else:
# # #           fontsize -= 1
# # #           txt.set_fontsize(fontsize)
# # #        fig.canvas.draw()
# # #     txts.append(txt)
# # #     elips.append(elps)
# # #     return txts + elips  # Fixed: + instead of ,
# # # # Set axis limits based on tree layout
# # # pos_temp = layout_o_tree(root)
# # # x_vals = [p[0] for p in pos_temp.values()]
# # # y_vals = [p[1] for p in pos_temp.values()]
# # # ax.set_xlim(min(x_vals) - 3, max(x_vals) + 3)
# # # ax.set_ylim(min(y_vals) - 2, max(y_vals) + 1)
# # # ax.set_aspect('equal')

# # # updating = FuncAnimation(
# # #                          fig= fig,
# # #                          func=draw_elivess,
# # #                      0              frames = len(layout_o_tree(root))  # Fixed: dynamic frames
# # #                         )
# # # plt.show()

# # class oranges():
# #     def __init__(self,price=90):
# #         self.price = price
    
# #     def off(self,offf):
# #         self.price = self.price -  self.price*offf


# #     def rt(self):
# #         p = self.price 
# #         return p
    


# # obj = oranges()

# # obj.off(0.2)

# # p = obj.rt()

# # print(p)


# # # obj = oranges()

# # obj.off(0.4)

# # p = obj.rt()


# # print(p)

# import numpy as np

# A = np.array([
#               [2,3],
#               [5,7],
#               [9,0]
#               ])

# #B = np.array([5,4])

# # ls = [A,B]

# class Calculator:
#     def __init__(self, multiplier):
#         self.multiplier = multiplier
#         print("duinit")

#     def __call__(self, x):
#          print(x * self.multiplier)


# # Create an object
# obj = Calculator(2)
# obj(5)

# # print(double.multiplier)     

# # print(double(5))            
# # print(double(10))            
    
    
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
                  left=childi[0],
                  right=childi[1]
   )

   school(root)

pos = {}

def layout_o_tree(node,x=0,y=0,dx=4):#,pos=None

   #  if pos == None: #this ensures pos={} only once
   #      pos = {}
    
    pos[node] = (x,-y)

    for val in node.left: # if node.left != None -> recursevily grows towards left branch1
        while val:
         layout_o_tree(node=val,x=x-dx,y=y-dx,dx=dx/2)#,pos=pos
    
    for val in  node.right:
        while val: 
         layout_o_tree(node=val,x=x+dx,y=y-dx,dx=dx/2)#,pos=pos
    
    return pos


vals = np.array([])

prev_child = None
curr_child = None

def school(child=None):
   
   if child == None:
     
     prev_child = child

     #position of s_lft and s_rght
     pos_S = layout_o_tree(prev_child)

     node,(x,y) = pos_S.items()

     draw_elivess(node,x,y)

   else:
    
    curr_child = child

    #pos of val

    x,y = pos[curr_child]
    
    #position of s_lft and s_rght of upcoming excldn val itself
    pos_S = layout_o_tree(curr_child,x,y)

 
    
txts  = []
elips = []

def draw_elivess(frame,node,x,y):

   #  pos = layout_o_tree(root)
    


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
                         child,
                         frames = None #update this bullshit
                        )

ax["right"].plot(infogain.H(comm.p()),comm.p())

plt.show()