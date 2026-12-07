import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.integrate import simpson 
from scipy.stats import uniform, norm
from matplotlib.widgets import Slider

# tips = sns.load_dataset("tips").dropna()

# tp = tips.loc[tips["tip"] != 0,"tip"]

# tp = norm.rvs(loc=100, scale=30, size=1000)

tp = np.linspace(2,200,2000)

def pdf(x):
 pdfi = norm.pdf(x,loc=np.mean(x),scale=np.std(x))
 return pdfi
# tp = uniform.pdf(tp,loc=-2,scale= 4)

# tp = pdf(tp)


class mc_viz(): 
 def __init__(self,x):
  self.x = x
 

 def f(self,sam):
    return np.log(sam)

 def mc_ing(self,a,b,sam):
  mcing = np.abs((b-a)*(np.sum(self.f(sam)) / len(sam))) 
  return mcing

 def ing(self):
   return simpson(self.f(self.x),self.x)


 def av_h(self,sam):
  avg_height =  np.sum(self.f(sam)) / len(sam)
  return avg_height
 
 
 
 def plot(self,n,a=2,b=200):
  if not hasattr(self, "fig"):
   self.fig, self.ax = plt.subplots()
   plt.subplots_adjust(bottom=0.25)
   self.slider = Slider(
                   ax = plt.axes([0.15, 0.08, 0.7, 0.03]),
                   label = "Number of Samples",
                   valmin= 1,
                   valmax = len(tp),
                   valinit= n,
                   valstep = 1
                   )

   def slider_update(val):
    self.plot(int(val), a=a, b=b)

   self.slider.on_changed(slider_update)
  else:
   self.ax.clear()

  sam = np.random.choice(self.x, size=n, replace=True)

  self.ax.hist(self.x, bins=30, alpha=0.4, label="population")
  self.ax.hist(sam, bins=30, alpha=1, label="sample")
  
  self.ax.text(0.05, 0.95, f"MC Integration Estimate: {self.mc_ing(a,b,sam):.4f}", transform=self.ax.transAxes, fontsize=12, verticalalignment='top')
  self.ax.text(0.05, 0.90, f"Simpson's Rule Estimate: {self.ing():.4f}", transform=self.ax.transAxes, fontsize=12, verticalalignment='top')
  
  self.ax.axhline(
               self.av_h(sam),
               color = "red",
               linestyle="--",
               linewidth=2
               )
  
  self.ax.set_xlabel("x")
  self.ax.set_ylabel("Frequency")
  self.ax.set_title(f"Monte Carlo Integration (n={n})") 

  self.fig.canvas.draw_idle()
  


 

obj = mc_viz(tp)
obj.plot(n=500)  

plt.show()



mc_viz(tp)