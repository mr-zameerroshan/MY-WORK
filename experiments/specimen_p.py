# import numpy as np
# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt

# from scipy.stats import rankdata
# from matplotlib.ticker import FormatStrFormatter

# tips = sns.load_dataset("tips").dropna()

# tips_fltrd_SS = tips[tips["smoker"] == "Yes"]

# tips_fltrd_SN = tips[tips["smoker"] == "No"]


# def sample(x):

#     boot_indices = np.random.choice(
#         len(x),
#         size=len(x),
#         replace=True
#     )

#     boot_sample = x.iloc[boot_indices]

#     return boot_sample


# # RANKS
# def ranks(x):

#     com_data = np.hstack((
#         tips_fltrd_SS["tip"],
#         tips_fltrd_SN["tip"]
#     ))

#     com_data_ranks = rankdata(com_data)

#     ranked_SS = com_data_ranks[:len(tips_fltrd_SS)]

#     ranked_SN = com_data_ranks[len(tips_fltrd_SS):]

#     if x == "SS":
#         return ranked_SS
#     else:
#         return ranked_SN


# print(ranks("SS"))
# print(ranks("SN"))


# def ci(x):

#     boot_medians = []

#     for i in range(2000):

#         boot_medians.append(
#             np.median(sample(x))
#         )

#     ci_negv, ci_posv = np.percentile(
#         boot_medians,
#         [2.5, 97.5]
#     )

#     return ci_negv, ci_posv


# def outliers(t, x):

#     Q1 = np.percentile(x, 25)
#     Q2 = np.percentile(x, 75)

#     IQR = Q2 - Q1

#     thres = 1.5 * IQR

#     outlier_low = Q1 - thres
#     outlier_high = Q2 + thres

#     if t == "outlier_high":
#         return outlier_high
#     else:
#         return outlier_low


# ax = plt.axes()

# samples = [
#     tips_fltrd_SS["tip"],
#     tips_fltrd_SN["tip"]
# ]

# label = [
#     "TIP BY SMOKER",
#     "TIP BY NON SMOKER"
# ]

# cols = ["tab:blue", "tab:orange"]

# bins = np.histogram_bin_edges(
#     tips["tip"],
#     bins=20
# )


# for s, b, col in zip(samples, label, cols):

#     bin_height, bin_edges, _ = ax.hist(
#         x=s,
#         bins=bins,
#         label=b,
#         alpha=0.2,
#         edgecolor="black",
#         color=col
#     )

#     # Outlier boundaries
#     lower = outliers("outlier_low", s)
#     upper = outliers("outlier_high", s)

#     bin_centers = (
#         bin_edges[:-1] + bin_edges[1:]
#     ) / 2

#     mask = (
#         (bin_centers > upper)
#         | (bin_centers < lower)
#     )

#     ax.fill_between(
#         x=bin_edges,
#         y1=0,
#         y2=np.append(
#             np.where(mask, bin_height, 0),
#             0
#         ),
#         step="post",
#         alpha=0.4,
#         color=col
#     )

#     # Bootstrap confidence interval of median
#     ci_negv, ci_posv = ci(s)

#     ax.axvspan(
#         ci_negv,
#         ci_posv,
#         alpha=0.2,
#         color=col,
#         label=f"{b} - MEDIAN CI"
#     )


# ax.set_xlabel("TIP AMOUNT (USD)")

# ax.set_ylabel("FREQUENCY")

# ax.xaxis.set_major_formatter(
#     FormatStrFormatter("$%.2f")
# )

# plt.legend()

# plt.show()


# import numpy as np
# import seaborn as sns
# import matplotlib.pyplot as plt
# from matplotlib.patches import Ellipse
# from matplotlib.animation import FuncAnimation
# import pandas as pd

# ax,fig = plt.subplot_mosaic([["left"],["right"]])

# outcomes = [0,1] # [no,yes]
# evidence = ["sunny","rainy","snowy"]

# def df():
#  badminton = pd.DataFrame(
#              {
#               "playono":np.random.choice(outcomes,size=66,replace=True),
#               "weather":np.random.choice(evidence,size=66,replace=True)
#               }
#              )
#  return badminton

# dfi = df()

# x = dfi["playono"]



# # def IG(s):#s is data
# #  for we in s:
# #   Ha = np.sum(entropy(p(we)))
# #  ig = entropy(p(s)) - Ha
# #  return ig

# class comm:
#  def __init__(self,S):
#     self.S = S

#  #method to calculate the probability of each unique value in the data
#  def p(x):
#   Counts = np.unique_counts(x)
#   p = Counts.counts / x.shape[0]
#   return p

   

# class Node:
#     def __init__(self,val,left=None,right=None):
#         self.val = val
#         self.left = left
#         self.right = right
        
# # root = Node("A",
# #                Node("B",
# #                          Node("D"),Node("E")),
# #                Node("C",
# #                          Node("F"),Node("E"))
# #              )

# class infogain(comm):
#    ig = np.array([])
   
#    def __init__(self,slft=None,srght=None):
#       self.slft = slft
#       self.srght = srght

#       #calling the method whenvr clss is instanttd
#       self.ig_()

#    def __call__(self):
#       return super().__call__(self.slft,self.srght)

#    def ig_(self,S):
#      infogain.ig =  np.append(infogain.ig,(self.H(self.p(S)) - (np.sum(self.slft)*self.H(self.slft) + np.sum(self.srght)*self.H(self.slft))/np.sum(S)))
      
#    def H(self,p):
#     Hi = -np.sum(p*np.log(p))
#     return Hi

#    def mds(self,x):
#     S = np.sort(x)
#     mds = []
#     for i in range(len(S)-1):
#      mds.append(np.median(S[i:i+2]))  
#     return np.asarray(mds)

#    #returns the index of the final t we want
#    def tstar(self):
#     mds = self.mds(self.S)

    
#     t = np.argmax(infogain.ig)
#     return t
   
   
# def child(x):
# #    p = pd.DataFrame({"p_srs":p(x)})
# #    p["P_srtd"] = np.sort(p["p_srs"])
#    p = comm.p(x)
#    p_srtd = np.sort(p)
#    t = np.array([])
#    ig_objs = np.array([])
#    for it,i,j in enumerate(p_srtd):
#       t = np.append(t,np.mean(i,j))
#       sl = [p<t[it]]
#       sr = [p>=t[it]]
#       ig_objs = np.append(ig_objs,infogain(slft=sl,srght=sr))

#    #creating an object 
#    obj = infogain()

#    #accessing the index of most informative threshold
#    t_star = obj.tstar()

#    #fetching the object from 
#    chidl = ig_objs[t_star]

#    #invoking the call method over the pobj_fetched to get lft,rght list
#    childi = chidl()

#    root = Node(
#                   val=t[t_star],
#                   left=chidl[0],
#                   right=childi[1]
#    )

#    return root

# def school(prev_child=None):

#    if prev_child == None:
#      prev_child = child()
#      return prev_child
#      #current_child = prev_child

#    else:
#       current_child = child(prev_child)
#       return current_child
   
 
# def layout_o_tree(node,x=0,y=0,dx=4,pos=None):

#     if pos == None: #this ensures pos={} only once
#         pos = {}
    
#     pos[node] = (x,-y)

#     if node.left: # if node.left != None -> recursevily grows towards left branch1
#         layout_o_tree(node=node.left,x=x-dx,y=y-dx,dx=dx/2,pos=pos)
    
#     if node.right:
#         layout_o_tree(node=node.right,x=x+dx,y=y-dx,dx=dx/2,pos=pos)
    
#     return pos

# txts  = []
# elips = []

# def draw_elivess(frame,root=root):

#     pos = layout_o_tree(root)
    
#     node,(x,y) = pos.items()

#     elipse = Ellipse(
#                       (x,y)[:frame], #centre o' elips
#                       width = 4.5,
#                       height= 1.64,
#                       facecolor="lightblue",
#                       edgecolor="black"
#                       )

#     elps, = ax["left"].add_patch(elipse)
    

#     fontsize  = 12

#     target_width = 4.15
#     target_height = 0.58

#     node_val =  node.val[frame]

#     if node.left:
#      txt, = ax["left"].annotate(
#                 text = node_val, #text
#                 xy = node.left[frame], # arrow head
#                 xytext = (x,y), #text pos
#                 arrowprops=dict(arrowstyle='fancy',color='red',lw=2,
#                              shrinkA = 2.25,shrinkB = 2.25,connectionstyle='arc3,rad=0.2'),
#                 fontsize=12,color='blue',ha='center',va='bottom'
#                 )
     
#     if node.right:
#      txt, = ax["left"].annotate(
#                 text = node_val, #text
#                 xy = node.right[frame], # arrow head
#                 xytext = (x,y), #text pos
#                 arrowprops=dict(arrowstyle='fancy',color='red',lw=2,
#                              shrinkA = 2.25,shrinkB = 2.25,connectionstyle='arc3,rad=0.2'),
#                 fontsize=12,color='blue',ha='center',va='bottom'
#                       )
    
#     if node.left == None and node.right == None:
     
#      txt, =  ax["left"].text(
#             x[frame], y[frame], node_val,
#                 ha='center', va='center', fontsize=10
#             )
    
#     fig.canvas.draw()
    
#     n = -1

#     while True:
#        renderer = fig.canvas.get_renderer()
#        bbox = txt.get_window_extent(renderer=renderer)
#        inv = ax.transData.inverted()
       
#        p1 = inv.transform((bbox.x0,bbox.y0))
#        p2 = inv.transform((bbox.x1,bbox.y1))

#        width_axes = p2[0]  - p1[0]

#        height_axes = p2[0]  - p1[0]

#        if width_axes <= target_width and height_axes <= target_height:
#           break
       
#        elif width_axes > target_width:
#           node_val = "node_val[n]\n" + node_val[n+1:]
#           n -= 1

#        else:
#           fontsize -= 1
#           txt.set_fontsize(fontsize)

#        fig.canvas.draw()

#     txts.append(txt)
#     elips.append(elps)
    
#     return txts,elips

# updating = FuncAnimation(
#                          draw_elivess,
#                          frames = len(root)
#                         )

# ax["right"].plot(infogain.H(comm.p()),comm.p())

# plt.show()