import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import multivariate_normal
from matplotlib.widgets import Slider,TextBox

# fig = plt.figure()

# f1 = fig.subfigures()
fig,ax = plt.subplots(figsize=(8,8))

def confidence_ellipse():

    list_axslb_txt = [
                    ([0.2, 0.08, 0.25, 0.05],"sample size",{"tbsample":1000}),
                    ([0.2, 0.025, 0.1, 0.04],"xmin",{"tbxmin":3}),
                    ([0.35, 0.025, 0.1, 0.04],"xmax",{"tbxmax":5}),
                    ([0.5, 0.025, 0.1, 0.04],"ymin",{"tbymin":3}),
                    ([0.65, 0.025, 0.1, 0.04],"ymax",{"tbymax":5})
                    ]
    
    err_txt = fig.text(
        0.5, 0.95,
        "",
        transform=fig.transFigure,
        ha="center",
        va="top",
        fontsize=14,
        color="red",
        fontweight="bold",
        bbox=dict(facecolor="none", edgecolor="red", boxstyle="round,pad=1")
    )
          
    def update_plot(covs,
                    n,
                    xmin,
                    xmax,
                    ymin,
                    ymax
                    ):
        
        # clear any previous error text when successfully updating the plot
        try:
            err_txt.set_text("")
        except Exception:
            pass

        #creating a grid of points to evaluate the multivariate normal distribution
        x = np.linspace(xmin,xmax,100)
        y = np.linspace(ymin,ymax,100)

        #covariance matrix
        sx = np.std(x)
        sy = np.std(y)

        cov = np.array([
                        [sx**2, covs * sx * sy],
                        [covs * sx * sy, sy**2]
                           ])

    
        #mean
        mu = np.array([np.mean(x),np.mean(y)])

        #creating a frozen distribution
        fd = multivariate_normal(mean = mu,cov=cov)

        #drawing samples from the frozen distribution
        sample = fd.rvs(size = n)

        #samples

        x1 = sample[:,0]
        x2 = sample[:,1]

        # grid/Z will be computed after expanding extents so contours are not truncated
        levels = [2.30, 5.99, 9.21]
        max_level = max(levels)

        # eigen-decomposition of covariance to get ellipse semi-axis lengths
        eigvals, eigvecs = np.linalg.eigh(cov)
        axis_lengths = np.sqrt(eigvals * max_level)

        # project semi-axes onto x and y to get bounding extents
        x_extent = abs(eigvecs[0, 0]) * axis_lengths[0] + abs(eigvecs[0, 1]) * axis_lengths[1]
        y_extent = abs(eigvecs[1, 0]) * axis_lengths[0] + abs(eigvecs[1, 1]) * axis_lengths[1]

        x_min = min(x1.min(), xmin, mu[0] - x_extent)
        x_max = max(x1.max(), xmax, mu[0] + x_extent)
        y_min = min(x2.min(), ymin, mu[1] - y_extent)
        y_max = max(x2.max(), ymax, mu[1] + y_extent)

        # add small padding
        x_pad = 0.05 * (x_max - x_min) if x_max > x_min else 1.0
        y_pad = 0.05 * (y_max - y_min) if y_max > y_min else 1.0

        # create a finer grid that covers the expanded extents for contour plotting
        x_grid = np.linspace(x_min - x_pad, x_max + x_pad, 300)
        y_grid = np.linspace(y_min - y_pad, y_max + y_pad, 300)
        X, Y   = np.meshgrid(x_grid, y_grid)
        XY = np.dstack((X, Y))
        diff = XY - mu
        Z = np.einsum(
            '...i,ij,...j->...',
            diff,
            np.linalg.inv(cov),
            diff
        )

        ax.clear()
        # scatter plot of the samples
        ax.scatter(x1, x2, alpha=0.5)

        # confidence ellipse contours (chi-squared levels for 2 DOF)
        ax.contour(X, Y, Z, levels=[2.30, 5.99, 9.21], cmap="viridis")

        ax.set_xlim(x_min - x_pad, x_max + x_pad)
        ax.set_ylim(y_min - y_pad, y_max + y_pad)

        fig.canvas.draw_idle()


    slider = Slider(
            ax = plt.axes([0.2, 0.001, 0.6, 0.03]),
            label = "covariance",
            valmin = -1,
            valmax = 1,
            valinit = 0,
            valstep = 0.001
            )
    
    #for R in range(6):
    # for (i,j,k),t,inti in zip(
    #                           list_axslb_txt,
    #                           (list(k.keys())[0] if isinstance(k,dict) else k for _,_,k in list_axslb_txt),
    #                           (k["tb"+ j.split(" ")[0]] if isinstance(k,dict) else k  for _, j, k in list_axslb_txt)
    #                          ):
    #     t = TextBox(
    #         ax = plt.axes(i),
    #         label = j,  
    #         initial = inti
    #         )
    previous_state = {}

    def refresh(_=None):

     try:   
       state ={
          
               "covs":float(slider.val),
                  "n": int(tbdict["tbsample"].text),
               "xmin": int(tbdict["tbxmin"].text),
               "xmax": int(tbdict["tbxmax"].text),
               "ymin": int(tbdict["tbymin"].text),
               "ymax": int(tbdict["tbymax"].text)

               }
       
       if state != previous_state and tbdict["tbxmin"].text <=tbdict["tbxmax"].text and tbdict["tbymin"].text <=tbdict["tbymax"].text :
          previous_state.clear()
          previous_state.update(state)
          update_plot(**state) # ** to unpack the state dictionary into keyword arguments for the update_plot function
          fig.canvas.draw_idle()

       elif tbdict["tbxmin"].text >= tbdict["tbxmax"].text or tbdict["tbymin"].text >= tbdict["tbymax"].text:
             err_txt.set_text("invalid input: xmin must be less than xmax and ymin must be less than ymax")

       
     except ValueError:
         err_txt.set_text("invalid input please enter valid numbers")
        
     
    # def slider_update(val):
    #     update_plot(float(slider.val),int(tbdict["tbsample"].text))

    
    # def submit_text(Text):
    #     try:
    #         update_plot(float(slider.val),int(Text))
    #     except ValueError:
    #         print("invalid number please enter a valid number")


    slider.on_changed(refresh)

    tbdict = {}

    def textbox(ax,tbname, label, initial):
        tb = TextBox(
            ax = plt.axes(ax),
            label = label,  
            initial = initial
            )
        tbdict[tbname] = tb

    #calling the textbox function in a loop to create multiple textboxes for each parameter
    for (i,j,k),t,inti in zip(
                              list_axslb_txt,
                              (j for _, j, _ in list_axslb_txt),
                              (k["tb"+ j.split(" ")[0]] if isinstance(k,dict) else k  for _, j, k in list_axslb_txt)
                              ):
        textbox(i,tbname = "tb"+ j.split(" ")[0], label = j, initial = inti)
    
    
    #functions and there calls to synchronize the slider and textbox updates
    
     
    for tb in tbdict.values():
        tb.on_submit(refresh)

        #plt.tight_layout()
    update_plot(covs=0,n=1000,xmin=3,xmax=5,ymin=3,ymax=5)

    plt.gca().set_aspect("equal")
    #plt.colorbar()
    plt.show()

    
confidence_ellipse()