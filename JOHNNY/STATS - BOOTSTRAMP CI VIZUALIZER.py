import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm
from scipy import stats
from matplotlib.widgets import Slider

penguins = sns.load_dataset("penguins").dropna()

bm = penguins["body_mass_g"]



#calculating ci
def ci(n,data,mu,sigma,type):

    #analytical
    up_bound = mu + 1.96*(sigma/np.sqrt(n))
    lo_bound =  mu - 1.96*(sigma/np.sqrt(n))
    
    #in-built
    ci = stats.t.interval(
                          confidence= 0.95,
                          df = len()-1,
                          loc = np.mean(data),
                          scale=stats.sem(data)
                          )
    return lo_bound,up_bound,ci

def plotting(n):
    mean = np.mean(n)

    sigma  = np.std(n)

    x = np.linspace(mean-3*sigma,mean+3*sigma,777)

    dist = norm.pdf(x,loc=mean,scale=sigma)
    
    sample = np.random.choice(dist,n,replace=False)

    plt.plot(x,sample)
 
    lo_a,up_a,lo_b,up_b = ci(n,sample,mean,sigma,"analytical")

    up_vs_a = dist >= up_a

    lo_vs_a = dist <= lo_a

    up_vs_b = dist >= up_b

    lo_vs_b = dist <= lo_b
    
    def fill(x,lo_val,up_val,col,al):
     plt.fill_between(x,lo_val,0,color = col,alpha=al)
     plt.fill_between(x,up_val,0,color = col,alpha=al)

    fill(x,up_vs_a,lo_vs_a,"blue",0.4)
    fill(x,up_vs_b,lo_vs_b,"red",0.2)


slider = Slider(
                plt.gca(),
                valmin= 66,
                valinit= 166,
                valmax= 666,
                valstep= 1
                )

def update_plot_sl(n):
    plotting(n)

slider.on_changed(update_plot_sl)

plt.show()