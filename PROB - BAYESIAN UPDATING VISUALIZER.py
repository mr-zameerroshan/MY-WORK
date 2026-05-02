import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.animation import FuncAnimation

#CREATING DATA

#EVIDENCE - BIASED OR UNBIASED (D)
cointp = ["B","UB"]

coins = np.random.choice(
                        cointp,
                         size = 7,
                         replace=True
                         )

B_ = 0
UB_ = 0
for c in  coins :                         
  if c == "B":
   B_ += 1
  else:
   UB_ += 1

B = B_ / B_ + UB_
UB = UB_ /  B_ + UB_

#C / T
flips_ = [0,1]

flips = np.random.choice(
                        flips_,
                        size = 7,
                        replace=True
                         )
a = 0.5
b = 0.5

#PRIOR
def Beta(a, b):
 
 #LIKELIHOOD
 def D_gv_C(C,D):
  return C**a + D**b
   
 #POSTERIOR
 def posterior(C,D,pval):
   pval = (D_gv_C(C,D)*C)/D
   return pval
 
 
 

 def cv(data,D,color,lstyl,lb):
  plt.plot(
           data,
           D,
           color=color,
           linestyle = lstyl,
           label = lb
           )

 lines = []
 current_line_1, = plt.plot([],[],color = "\033[91m")
 current_line_2, = plt.plot([],[],color = "#FF7F7F")
  
 def plot():

  #distribution of data as Cist
  plt.hist(flips)

  current_line_1.set_data(flips,posterior(UB,flips,a))
  current_line_2.set_data(flips,posterior(B,flips,b))

  #prior
  pr_b = cv(flips,B,"#FF69B4","-.","prior/Biased")
  pr_ub = cv(flips,UB,"#FFD1DC","-","prior/UnBiased")

  #posterior  
  po_ub = cv(flips,posterior(UB,flips,a),"\033[90m","-","updated-ub")
  po_b = cv(flips,posterior(B,flips,b),"#D3D3D3","-","updated-b")

  #likelihood
  ld_ub = cv(flips,D_gv_C(UB,flips), "#39FF14","--","likelihood-ub")
  ld_b = cv(flips,D_gv_C(B,flips),"#6CF394","--","likelihood-b")

  lines.append(pr_b,pr_ub,po_b,po_ub,ld_b,ld_ub)

  return [current_line_1,current_line_2] + lines

upading = FuncAnimation(
                        plt.gcf(),
                        Beta,
                        iter = 8
                         )



  