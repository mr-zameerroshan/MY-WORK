import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import uniform
from matplotlib.widgets import Slider

tips = sns.load_dataset("tips").dropna()

tp = tips["tip"]

# tp = norm.pdf(tp,loc=np.mean(tp),scale=np.std(tp))
tp = uniform.pdf(tp,loc=-2,scale= 4)
print(tp.ndim)

def mc_viz(x):

 def f(x):
  return np.log(x)

 def mc_ing(a,b):
  mcing = (b-a)*(np.sum(f(x)) / len(x))
  return mcing

 def ing():
  for xi in x :
   if xi != 0:
    return 1/xi
   else:
    return 0
 
 def av_h(x):
  avg_height =  np.sum(f(x)) / len(x)
  return avg_height
 
 def plot(n,a=0,b=1):

  tp_sam = np.random.choice(tp,size = n,replace=True)
  plt.gca().clear()
  #plotting the curve
  plt.plot(tp_sam,f(tp_sam))
  
  #hist of og ing
  plt.hist(
            ing()
            )
  
  #hist of mc ing
  plt.hist(
            mc_ing(a,b)
            )
  
  plt.axhline(
               av_h(tp_sam),
               color = "black",
               linestyle="--"
               )
  

#   plt.scatter(
#                tp,
#                color = "green" if f(mc_ing(a,b)) <= np.max(f(tp)) else "red"
#               )
  print(f(tp_sam).shape)
  plt.gcf().canvas.draw_idle()
  

 plot(500)

 slider = Slider(
                  ax = plt.axes([0.2, 0.15, 0.6, 0.04]),
                  valmin= 1,
                  valmax = len(tp),
                  valinit= 500,
                  valstep = 1

                  )

 def slider_update(val):
  plot(val)

 slider.on_changed(slider_update)
 plt.show()

mc_viz(tp)