import numpy as np
import pandas as pd
import seaborn as sns
#import seaborn.objects as so
import matplotlib.pyplot as plt
from scipy.stats import rankdata
from matplotlib.ticker import FormatStrFormatter

tips  =  sns.load_dataset("tips").dropna()

tips_fltrd_SS = tips[tips["smoker"] == "Yes"]

tips_fltrd_SN = tips[tips["smoker"] == "No"]

def sample(x):
 boot_indices = np.random.choice(len(x),size=len(x),replace=True)
 boot_sample = x.iloc[boot_indices]
 return boot_sample
print(sample(tips_fltrd_SS["tip"]).shape)
print(sample(tips_fltrd_SN["tip"]).shape)
#RANKS
def ranks(x):
 tips["com_data"] = np.hstack((sample(tips_fltrd_SS["tip"])
                      ,sample(tips_fltrd_SN["tip"])))
 
 com_data_ranks = rankdata(sample(tips["com_data"]))
 com_data_ranks_indices = np.unique(com_data_ranks,return_counts=False,return_index=True)
 ranked_SS = tips_fltrd_SS["tip"][com_data_ranks_indices]
 ranked_SN = tips_fltrd_SN["tip"][com_data_ranks_indices]
 
 if x == "SS":
   return ranked_SS
 else:
   return ranked_SN

print(ranks("SS"))
print(ranks("SN"))

def ci(x,var):
  ci_posv = np.median(sample(x)) + (1.96*((np.std(x))/(np.sqrt(x.shape[0]))))
  ci_negv = np.median(sample(x)) - (1.96*((np.std(x))/(np.sqrt(x.shape[0]))))
  if var == "posv":
    return ci_posv
  else:
    return ci_negv 

def outliers(t,x):
 Q1 =  np.percentile(x,25)
 Q2 =  np.percentile(x,75)
 IQR = Q2 - Q1
 thres = 1.5*IQR
 outlier_low = IQR - thres
 outlier_high = IQR + thres
 
 if t == "outlier_high":
     return outlier_high
 else:
     return outlier_low

 


ax = plt.axes()
samples = [sample(tips_fltrd_SS["tip"]),sample(tips_fltrd_SN["tip"])]
label = ["TIP BY SMOKER","TIP BY NON SMOKER"]

for s,b in zip(samples,label):
 bin_height,bin_edges,_ = ax.hist(x=s,label=b,alpha = .1,edgecolor="black")
 ax.fill_between(x=bin_edges,y1=0,y2=np.append(bin_height,0),step="post",
                   where=((bin_edges>=outliers("outlier_high",s)) | (bin_edges <= outliers("outlier_low",s)))
                                                                 ,alpha=.4,label = "outliers".upper())
 ax.fill_between(x=bin_edges,y1=0,y2=np.append(bin_height,0),step="post",
                   where=((bin_edges <= ci(s,"posv")) | (bin_edges <= ci(s,"negv")))
                                                                 ,alpha=.2,label = "ci".upper(),color="red")

ax.set_xlabel("TIP GIVEN BY SMOKER VS NON-SMOKER")
ax.set_ylabel("AMOUNT IN USD $")

plt.gca().yaxis.set_major_formatter(plt.FormatStrFormatter("$%d"))
plt.legend()

plt.show()