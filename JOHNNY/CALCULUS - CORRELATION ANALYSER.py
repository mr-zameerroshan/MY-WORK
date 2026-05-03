import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.widgets import RadioButtons

#1)LOADING AND CLEANING DATASET
penguins = sns.load_dataset("penguins")

penguins_clean = penguins[penguins["body_mass_g"].notna() & penguins["flipper_length_mm"].notna()]

flipper_l = penguins_clean["flipper_length_mm"]

body_ms = penguins_clean["body_mass_g"]

#STACKING BOTH COLOUMNS COLOUMN-WISE
fl_n_bm = np.column_stack((flipper_l,body_ms))


#parametric synthetic data

#multivariable

#MEAN,VARIANCE CALCULATING 
def mean(x):
    return np.mean(x)

mul = mean(flipper_l)
mub = mean(body_ms)

mu = np.vstack([mul,mub]).flatten()

sigma = np.array([np.var(flipper_l),np.var(body_ms)])


#COVARIANCE OF POPULATION
covariance_pop = np.cov(fl_n_bm,rowvar=False)

#CORRELATION OF POPULATION
correlation_pop  = np.corrcoef(fl_n_bm,rowvar=False)
                  #rowvar if True tells the numpy that each row represents a variable.
                  #                                where each coloumn represents a frequency.


#CREATING PARAMETIC SYNTHETIC DATA
para_syn = np.random.multivariate_normal(mean=mu,cov=covariance_pop,size=5967)


#Non-parametric synthetic data

#Bootstramping


#CREATING NON-PARAMETIC SYNTHETIC DATA
boot_sample_indices = np.random.choice(len(fl_n_bm),size=len(fl_n_bm),replace=True)
                  #replace if True each value can appear any no.of of times puts the values back to the data set.
                  #        if false each value appears exactly once doesn"t put the values back to the data set.

boot_sample = fl_n_bm[boot_sample_indices]

#covariance of synthetic data
covariance_psyn = np.cov(para_syn,rowvar=False)

covariance_npsyn = np.cov(boot_sample,rowvar=False)

#correlation of synthetic data

correlation_psyn  = np.corrcoef(para_syn,rowvar=False)

correlation_npsyn  = np.corrcoef(boot_sample,rowvar=False)


#PLOTTING

# fig,ax = plt.subplots()

fig = plt.figure(figsize=(10,6))

ax = fig.add_axes([0.35, 0.1, 0.50, 0.8])

cax = fig.add_axes([0.88, 0.1, 0.03, 0.8])


def mask_uppertr(dt):
   return np.triu(np.ones_like(dt,dtype=bool))


# cbar = None
def plot(dt,kind):
   #  global cbar
 
   ax.clear()
   cax.clear()
 #fig.clf()
   #  if cbar is not None and cbar.ax is not None:
   #   cbar.remove()
   #   cbar = None

   if kind == "cov":
     hm = sns.heatmap(data=dt,ax=ax,annot=True,mask=mask_uppertr(dt),cbar_ax=cax,fmt=".2f")
   else:
     hm = sns.heatmap(data=dt,ax=ax,annot=True,vmin=-1,mask=mask_uppertr(dt),vmax=1,cbar_ax=cax,fmt=".2f")
   fig.canvas.draw_idle()

   #  cbar = hm.collections[0].colorbar


#Initial plot
plot(covariance_psyn,kind="cov")



#RADIO BUTTONS

#creating radio button aspects
ras = plt.axes([0.02, 0.4, 0.31, 0.25])

radio = RadioButtons(ras,("covariance of parametric synthetic data","covariance of non parametric synthetic data"
                          ,"correlation of parametric synthetic data","correlation of non parametric synthetic data"))

def update(choice):
    
    if choice == "covariance of parametric synthetic data":
       plot(covariance_psyn,"cov")
    elif choice == "covariance of non parametric synthetic data":
       plot(covariance_npsyn,"cov")
    elif  choice == "correlation of parametric synthetic data":
       plot(correlation_psyn,"corr")
    elif choice == "correlation of non parametric synthetic data":
       plot(correlation_npsyn,"corr")
    


radio.on_clicked(update)

plt.show()
