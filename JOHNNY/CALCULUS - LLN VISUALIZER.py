import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import time
from matplotlib.widgets import Slider
# import matplotlib.colors as colors
# import matplotlib.cm as cm
#from scipy.stats import uniform,norm,expon

t1 = time.time()
class LLNVisualizer: 

    def __init__(self):
      self.df = pd.DataFrame({"xn":np.random.randint(-2,2,25),
                             # "xu":np.linspace(-2,2,25),
                             #"ex":np.exp(np.linspace(-2,2,25))
                              })
      
    def plotting(self):
        df = self.df

        fig,ax = plt.subplots()
        plt.subplots_adjust(bottom=0.25)
        
        # cmap = cm.plasma
        # for f,c in zip(list_df,list_col):
        #  norm = colors.Normalize(vmin=np.min(f[c]),vmax=np.max(f[c]))
        #  cbar = cmap(norm(f[c]))

         #calculating population mean

        def mean(x):
         return np.mean(x)
        
        


        sns.histplot(ax=ax,data=df,x=df["xn"],kde=True,color="blue")
        ax.axvline(mean(df["xn"]),label="MEAN",linestyle="--",color="black")
        plt.tight_layout()
        
        ax_s = plt.axes([0.2, 0.1, 0.6, 0.03])

        slider = Slider(ax=ax_s,
                        label ="sample size(n)",
                        valmin=2,
                        valmax=len(df),
                        valinit= len(df),
                        valstep=1
                        )

        def Update_plot(val):
          n = int(slider.val)
          sample = df["xn"].iloc[:n]
        #   def sample_mean(x):
        #    return np.mean(x[:n])
          ax.cla()
          sns.histplot(ax=ax,data=df,x=sample,kde=True,color="blue")
          ax.axvline(mean(sample),label="SAMPLE MEAN",linestyle="--",color="red")
          ax.axvline(mean(df["xn"]),label="MEAN",linestyle="--",color="black")
          ax.legend()
          fig.canvas.draw_idle()
        slider.on_changed(Update_plot)
        plt.tight_layout()
        
        plt.show()
    T = time.time() - t1 
    print("{} class ran in {}s".format("LLNVisualizer",T))
    
obj = LLNVisualizer()
obj.plotting()


