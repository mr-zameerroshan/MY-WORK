import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import time
from matplotlib.widgets import Slider,TextBox
# import matplotlib.colors as colors
# import matplotlib.cm as cm
#from scipy.stats import uniform,norm,expon

t1 = time.time()
class CLTVisualizer: 

    def __init__(self):
      self.df = pd.DataFrame({"xn":np.random.randint(-2,2,25)
                             #,"xu":np.linspace(-2,2,25),
                             #"ex":np.exp(np.linspace(-2,2,25))
                              })
      
    def plotting(self):
        df = self.df

        fig,ax = plt.subplots()
        fig.subplots_adjust(bottom=.35)
        
        # cmap = cm.plasma
        # for f,c in zip(list_df,list_col):
        #  norm = colors.Normalize(vmin=np.min(f[c]),vmax=np.max(f[c]))
        #  cbar = cmap(norm(f[c]))

        #calculating population mean

        def mean(x):
         return np.mean(x)
      
        def plot(n,reps):

          means = []
          for _ in range((reps+1)):
           sample = np.random.choice(df["xn"],size=n,replace=True)
           means.append(mean(sample))

          ax.cla()
          sns.histplot(data=means,ax=ax,kde=True,color="blue")            
          ax.axvline(mean(df["xn"]),label="POPULATION MEAN",linestyle="--",color="black")
          ax.axvline(mean(means),label="SAMPLE MEAN",linestyle="--",color="red")  
          fig.canvas.draw_idle()
          ax.legend()

        #Initial values and initial plot
        n0 = 5 #sample size 
        reps0 = 345 #no.of times sampling should happen
        plot(n0,reps0)

        #slider aspects
        ax_s = plt.axes([0.2, 0.15, 0.6, 0.04])

        #Text box aspects
        ax_t = plt.axes([0.2, 0.22, 0.25, 0.05])

        slider = Slider(ax=ax_s,
                        label ="SAMPLE SIZE(n)",
                        valmin=2,
                        valmax=len(df),
                        valinit= n0,
                        valstep=1,
                        )
        
        text_box  = TextBox(ax=ax_t,
                            label ="NO.OF SAMPLES",
                            initial= str(reps0)
                            )
       
           
        def slider_update(val):
           plot(int(slider.val),int(text_box.text))

                   
        def submit_text(Text):
          try:
            plot(int(slider.val),int(Text))

          except ValueError:
             print("invalid number please enter a valid number")
        

        slider.on_changed(slider_update)
        text_box.on_submit(submit_text)
        # plt.tight_layout() #Disclaimer:dont use tight_layout if using subplot_adjust

        plt.show()
    T = time.time() - t1 
    print("{} class ran in {}s".format("CLTVisualizer",T))
    
obj = CLTVisualizer()
obj.plotting()


