import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import time
# import matplotlib.colors as colors
# import matplotlib.cm as cm
from scipy.stats import uniform,norm,expon

t1 = time.time()
class DistributionSimulator: 

    def __init__(self):
      self.df = pd.DataFrame({"xn":np.random.randint(-2,2,25),
                              "xu":np.linspace(-2,2,25),
                              "ex":np.exp(np.linspace(-2,2,25))})
    def plotting(self):
        df = self.df

        fig,ax = plt.subplots(3)
        
        list_col = ["ex","xn","xu"]
        
        colors = ["red","blue","yellow"]
        # cmap = cm.plasma
        # for f,c in zip(list_df,list_col):
        #  norm = colors.Normalize(vmin=np.min(f[c]),vmax=np.max(f[c]))
        #  cbar = cmap(norm(f[c]))


            #counts    --> no.of bins
            #bin_edges --> list of all end points and start points of bins
        for a,x,color in zip(ax,list_col,colors):
          sns.histplot(ax=a,data=df,x=x,kde=True,color=color)
            
        mu = np.mean(df["xn"])

        sigma = np.sqrt((np.square(df["xn"]-mu))/len(df["xn"]))

        fx_n = norm.pdf(df["xn"],loc=mu,scale=sigma)

        fx_u = uniform.pdf(df["xu"],loc=-2,scale=4)

        fx_ex = expon.pdf(df["ex"],loc=mu)


        # calculating theroetical mean/var

        # lists for loops
        def bin_edges(df):
          counts,bin_edges = np.histogram(df)
          return bin_edges


        list_b = [fx_n,fx_u,fx_ex]

        list_c = [df["xn"],df["xu"],df["ex"]]

        list_d = [bin_edges(df["xn"]),bin_edges(df["xu"]),bin_edges(df["ex"])]

        list_e = []

        for edges in list_d :
          for i in range((len(edges)-1)):
            dx = np.mean(edges[i+1] - edges[i])
            list_e.append(dx)

        theoretical_mean_var = []


        for f,x,dx in zip(list_b,list_c,list_e):

         def E(x):
           return np.sum(x*f*dx)
 
         V = E(np.square(x-E(x)))

         if V == 0 or V == None or E(x) == None:
          continue
         else:
           meann_var = E(x)/V
         theoretical_mean_var.append(meann_var)
         #calculating empirical mean/var

        empirical_mean_var = []

        for x in list_c:
         def mean(x):
          return np.mean(x)
         variance = mean(np.square(x - mean(x)))
         if variance == 0 or variance == None or mean(x) == None:
           continue
         else:
           meann_var = mean(x)/variance
           empirical_mean_var.append(meann_var)


        # list_f = [n,u,ex]
        list_g = ["NORMAL DISTRIBUTION","UNIFORM DISTRIBUTION","EXPONENTIAL DISTRIBUTION"]
        for a,tm_v,em_v,lb in zip(ax,theoretical_mean_var,empirical_mean_var,list_g):
          print("{} : EMPIRICAL MEAN/VARIENCE VALUE = {} , THOERETICAL MEAN/VARIENCE VALUE = {}".format(lb,em_v,tm_v))
          a.axvline(em_v,label="EMPIRICAL MEAN/VARIENCE",linestyle="--",color="blue")
          a.axvline(tm_v,label="THOERETICAL MEAN/VARIENCE",linestyle="--",color="purple")
          a.set_title(lb)
          a.legend(loc="upper right")
 
        plt.tight_layout()
        plt.show()

    T = time.time() - t1 
    print("{}class ran in {}s".format("DistributionSimulator",T))

obj = DistributionSimulator()
obj.plotting()
