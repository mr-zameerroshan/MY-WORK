# import numpy as np
# import pandas as pd
# import seaborn as sns
# # #import seaborn.objects as so
# import matplotlib.pyplot as plt
# # from matplotlib.ticker import FormatStrFormatter
# # class HypothesisTester:
# # #  outliers = []
# #  def __init__(self):
# #    pass
   

# #  #SAMPLNG
# #  @classmethod
# #  def sample(self,x):
# #    boot_indices = np.random.choice(len(x),size=len(x),replace=True)
# #    boot_sample = x.iloc[boot_indices]
# #    self.boot_sample = boot_sample
# #    return self.boot_sample
# # #  #RANKS
# # #  def ranks(self):
# # #   rank = []
# # #   rept = []
# # #   count = 1
# # #   boot_ascend = np.sort(self.boot_sample)
# # #   for i,n in zip(boot_ascend,range(len(boot_ascend))):
# # #     if i in rank:
# # #       rank.remove(i)
# # #       count += 1
# # #     else:
# # #       rank.append(n)
    


 
# #  #,data=tips_fltrd_SS,data=tips_fltrd_SN

# # #  print(sample(tips_fltrd_SS["smoker"]))
# # #  print(sample(tips_fltrd_SN["smoker"]))

# # #  def sort_len(self,x):
# # #    return len(np.sort(x))

# # #  def median(self,x):
# # #    sort_len = self.sort_len(x)
# # #    if sort_len % 2 == 0:
# # #     return (np.sort[sort_len/2] + np.sort[(sort_len/2)+1])/2 
# # #    else:
# # #     return np.sort[(sort_len+1)/2]

# # #  def q1(self,x):
# # #    sort_len = self.sort_len(x)
# # #    q1 = self.median()
 
# #  @classmethod
# #  def p_value_reg(self,x):
   
# #    Q1 =  x.quantile([.25])
# #    Q2 =  x.quantile([.75])
# #    IQR = Q2- Q1
# #    thres = 1.5*IQR ()
# #    outlier_low = IQR - thres
# #    outlier_high = IQR + thres
# #    self.outlier_low = outlier_low
# #    self.outlier_high = outlier_high
# #    return self.outlier_high,self.outlier_low
 
# #  def plotting(self):
# #   tips  =  sns.load_dataset("tips").dropna()

# #   tips_fltrd_SS = tips[tips["smoker"] == "Yes"]

# #   tips_fltrd_SN = tips[tips["smoker"] == "No"]
  
# #   ax = plt.axes()
# #   samples = [list(self.sample(tips_fltrd_SS["smoker"])),list(self.sample(tips_fltrd_SN["smoker"]))]
# #   label = ["SMOKER","NON SMOKER"]
# #   for s,b in zip(samples,label):
# #    bin_height,bin_edges,_ = ax.hist(x=s,label=b)
# #    ax.fill_between(x=bin_edges,y1=0,y2=np.append(bin_height,0),step="post",
# #                    where=(bin_edges>=self.outlier_high or bin_edges <= self.outlier_low))

# #   ax.set_xlabel("TIP GIVEN BY SMOKER VS NON-SMOKER")
# #   ax.set_ylabel("AMOUNT IN USD $")

# #   plt.gca().yaxis.set_major_formatter(plt.FormatStrFormatter("$%d"))
# #   plt.legend()

# #   plt.show()

# # obj = HypothesisTester()
# # obj.plotting()


# df  = sns.load_dataset("penguins").dropna()

# # # print(df.info())
# # for col in df.select_dtypes(include=["object","category"]):
# # #  if isinstance():
# #   print(col,df[col].unique())


# # df = df[df['species'] == 'Adelie']

# print(df.dtypes)

# counts  = df['species'].value_counts()

# plt.pie(
#         counts.values,
#         labels=counts.index,
#         autopct="%1.1f%%",
#         wedgeprops={"width": 0.4},
#         explode=[0.1,0,0]
#           )

# plt.show()
import numpy as np

# n = np.linspace(0,1,15)

# y = np.log(0.5)

# print(y)

# import matplotlib.pyplot as plt


# plt.plot(n,y,color="blue")


# plt.show()
# z = np.sum(n+y)

# b = n/8

# print(b)


# cointp = ["B","UB"]

# coins = np.random.choice(
#                         cointp,
#                          size = 7,
#                          replace=True
#                          )


# unq_vals, counts = np.unique(coins, return_counts=True)


def p(x):
  Counts = np.unique_counts(x)
  p = Counts.counts / x.shape[0]
  return p

x = np.array([1,1,1,0,0,0,0,0,0,0])
S = np.sort(x)
mds = []
for i in range(len(S)-1):
  mds.append(np.median(S[i:i+2]))  
print(mds)