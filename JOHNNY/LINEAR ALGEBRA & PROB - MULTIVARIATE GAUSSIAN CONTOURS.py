# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns
# from scipy.stats import multivariate_normal
# from matplotlib.widgets import Slider,TextBox

# # fig = plt.figure()

# # f1 = fig.subfigures()
# fig,ax = plt.subplots(figsize=(8,8))

# def confidence_ellipse():

#     list_axslb_txt = [
#                     ([0.2, 0.08, 0.25, 0.05],"sample size",{"tbsample":1000}),
#                     ([0.2, 0.025, 0.1, 0.04],"xmin",{"tbxmin":3}),
#                     ([0.35, 0.025, 0.1, 0.04],"xmax",{"tbxmax":5}),
#                     ([0.5, 0.025, 0.1, 0.04],"ymin",{"tbymin":3}),
#                     ([0.65, 0.025, 0.1, 0.04],"ymax",{"tbymax":5})
#                     ]
    
#     err_txt = fig.text(
#         0.5, 0.95,
#         "",
#         transform=fig.transFigure,
#         ha="center",
#         va="top",
#         fontsize=14,
#         color="red",
#         fontweight="bold",
#         bbox=dict(facecolor="none", edgecolor="red", boxstyle="round,pad=1")
#     )
          
#     def update_plot(covs,
#                     n,
#                     xmin,
#                     xmax,
#                     ymin,
#                     ymax
#                     ):
        
#         # clear any previous error text when successfully updating the plot
#         try:
#             err_txt.set_text("")
#         except Exception:
#             pass

#         #creating a grid of points to evaluate the multivariate normal distribution
#         x = np.linspace(xmin,xmax,100)
#         y = np.linspace(ymin,ymax,100)

#         #covariance matrix
#         sx = np.std(x)
#         sy = np.std(y)

#         cov = np.array([
#                         [sx**2, covs * sx * sy],
#                         [covs * sx * sy, sy**2]
#                            ])

    
#         #mean
#         mu = np.array([np.mean(x),np.mean(y)])

#         #creating a frozen distribution
#         fd = multivariate_normal(mean = mu,cov=cov)

#         #drawing samples from the frozen distribution
#         sample = fd.rvs(size = n)

#         #samples

#         x1 = sample[:,0]
#         x2 = sample[:,1]

#         # grid/Z will be computed after expanding extents so contours are not truncated
#         levels = [2.30, 5.99, 9.21]
#         max_level = max(levels)

#         # eigen-decomposition of covariance to get ellipse semi-axis lengths
#         eigvals, eigvecs = np.linalg.eigh(cov)
#         axis_lengths = np.sqrt(eigvals * max_level)

#         # project semi-axes onto x and y to get bounding extents
#         x_extent = abs(eigvecs[0, 0]) * axis_lengths[0] + abs(eigvecs[0, 1]) * axis_lengths[1]
#         y_extent = abs(eigvecs[1, 0]) * axis_lengths[0] + abs(eigvecs[1, 1]) * axis_lengths[1]

#         x_min = min(x1.min(), xmin, mu[0] - x_extent)
#         x_max = max(x1.max(), xmax, mu[0] + x_extent)
#         y_min = min(x2.min(), ymin, mu[1] - y_extent)
#         y_max = max(x2.max(), ymax, mu[1] + y_extent)

#         # add small padding
#         x_pad = 0.05 * (x_max - x_min) if x_max > x_min else 1.0
#         y_pad = 0.05 * (y_max - y_min) if y_max > y_min else 1.0

#         # create a finer grid that covers the expanded extents for contour plotting
#         x_grid = np.linspace(x_min - x_pad, x_max + x_pad, 300)
#         y_grid = np.linspace(y_min - y_pad, y_max + y_pad, 300)
#         X, Y   = np.meshgrid(x_grid, y_grid)
#         XY = np.dstack((X, Y))
#         diff = XY - mu
#         Z = np.einsum(
#             '...i,ij,...j->...',
#             diff,
#             np.linalg.inv(cov),
#             diff
#         )

#         ax.clear()
#         # scatter plot of the samples
#         ax.scatter(x1, x2, alpha=0.5)

#         # confidence ellipse contours (chi-squared levels for 2 DOF)
#         ax.contour(X, Y, Z, levels=[2.30, 5.99, 9.21], cmap="viridis")

#         ax.set_xlim(x_min - x_pad, x_max + x_pad)
#         ax.set_ylim(y_min - y_pad, y_max + y_pad)

#         fig.canvas.draw_idle()


#     slider = Slider(
#             ax = plt.axes([0.2, 0.001, 0.6, 0.03]),
#             label = "covariance",
#             valmin = -1,
#             valmax = 1,
#             valinit = 0,
#             valstep = 0.001
#             )
    
#     #for R in range(6):
#     # for (i,j,k),t,inti in zip(
#     #                           list_axslb_txt,
#     #                           (list(k.keys())[0] if isinstance(k,dict) else k for _,_,k in list_axslb_txt),
#     #                           (k["tb"+ j.split(" ")[0]] if isinstance(k,dict) else k  for _, j, k in list_axslb_txt)
#     #                          ):
#     #     t = TextBox(
#     #         ax = plt.axes(i),
#     #         label = j,  
#     #         initial = inti
#     #         )
#     previous_state = {}

#     def refresh(_=None):

#      try:   
#        state ={
          
#                "covs":float(slider.val),
#                   "n": int(tbdict["tbsample"].text),
#                "xmin": int(tbdict["tbxmin"].text),
#                "xmax": int(tbdict["tbxmax"].text),
#                "ymin": int(tbdict["tbymin"].text),
#                "ymax": int(tbdict["tbymax"].text)

#                }
       
#        if state != previous_state and tbdict["tbxmin"].text <=tbdict["tbxmax"].text and tbdict["tbymin"].text <=tbdict["tbymax"].text :
#           previous_state.clear()
#           previous_state.update(state)
#           update_plot(**state) # ** to unpack the state dictionary into keyword arguments for the update_plot function
#           fig.canvas.draw_idle()

#        elif tbdict["tbxmin"].text >= tbdict["tbxmax"].text or tbdict["tbymin"].text >= tbdict["tbymax"].text:
#              err_txt.set_text("invalid input: xmin must be less than xmax and ymin must be less than ymax")

       
#      except ValueError:
#          err_txt.set_text("invalid input please enter valid numbers")
        
     
#     # def slider_update(val):
#     #     update_plot(float(slider.val),int(tbdict["tbsample"].text))

    
#     # def submit_text(Text):
#     #     try:
#     #         update_plot(float(slider.val),int(Text))
#     #     except ValueError:
#     #         print("invalid number please enter a valid number")


#     slider.on_changed(refresh)

#     tbdict = {}

#     def textbox(ax,tbname, label, initial):
#         tb = TextBox(
#             ax = plt.axes(ax),
#             label = label,  
#             initial = initial
#             )
#         tbdict[tbname] = tb

#     #calling the textbox function in a loop to create multiple textboxes for each parameter
#     for (i,j,k),t,inti in zip(
#                               list_axslb_txt,
#                               (j for _, j, _ in list_axslb_txt),
#                               (k["tb"+ j.split(" ")[0]] if isinstance(k,dict) else k  for _, j, k in list_axslb_txt)
#                               ):
#         textbox(i,tbname = "tb"+ j.split(" ")[0], label = j, initial = inti)
    
    
#     #functions and there calls to synchronize the slider and textbox updates
    
     
#     for tb in tbdict.values():
#         tb.on_submit(refresh)

#         #plt.tight_layout()
#     update_plot(covs=0,n=1000,xmin=3,xmax=5,ymin=3,ymax=5)

#     plt.gca().set_aspect("equal")
#     #plt.colorbar()
#     plt.show()

    
# confidence_ellipse()


import numpy as np
import matplotlib.pyplot as plt

from scipy.stats import chi2
from matplotlib.widgets import Slider, Button


def covariance_matrix(sigma_x, sigma_y, rho):
    """Construct a positive definite covariance matrix."""

    if sigma_x <= 0 or sigma_y <= 0:
        raise ValueError("Standard deviations must be positive")

    if not -1 < rho < 1:
        raise ValueError("Correlation must be between -1 and 1")

    return np.array([
        [sigma_x**2, rho * sigma_x * sigma_y],
        [rho * sigma_x * sigma_y, sigma_y**2]
    ])


def gaussian_samples(mu, cov, standard_samples):
    """Generate correlated Gaussian observations."""

    L = np.linalg.cholesky(cov)

    return mu + standard_samples @ L.T


def mahalanobis_squared(points, mu, cov):
    """Calculate squared Mahalanobis distances."""

    diff = points - mu

    L = np.linalg.cholesky(cov)

    transformed = np.linalg.solve(L, diff.T)

    return np.sum(transformed**2, axis=0)


def gaussian_pdf(points, mu, cov):
    """Evaluate the multivariate Gaussian PDF."""

    dimension = len(mu)

    L = np.linalg.cholesky(cov)

    log_det = 2 * np.sum(np.log(np.diag(L)))

    distances = mahalanobis_squared(points, mu, cov)

    log_pdf = -0.5 * (
        dimension * np.log(2 * np.pi)
        + log_det
        + distances
    )

    return np.exp(log_pdf)


def probability_ellipse(mu, cov, probability):
    """Construct a Gaussian probability ellipse."""

    level = chi2.ppf(probability, df=2)

    eigenvalues, eigenvectors = np.linalg.eigh(cov)

    # Arrange eigenvalues in descending order.
    order = np.argsort(eigenvalues)[::-1]

    eigenvalues = eigenvalues[order]
    eigenvectors = eigenvectors[:, order]

    # Semi-axis lengths.
    axis_lengths = np.sqrt(level * eigenvalues)

    theta = np.linspace(0, 2 * np.pi, 500)

    unit_circle = np.array([
        np.cos(theta),
        np.sin(theta)
    ])

    # Scale, rotate and translate the unit circle.
    ellipse = (
        eigenvectors
        @ np.diag(axis_lengths)
        @ unit_circle
    ).T + mu

    return ellipse, axis_lengths, eigenvectors


class GaussianVisualizer:

    def __init__(self):

        self.rng = np.random.default_rng(42)

        self.max_samples = 5000

        self.standard_samples = self.rng.standard_normal(
            (self.max_samples, 2)
        )

        self.probabilities = [0.50, 0.95, 0.99]

        self.colors = [
            "royalblue",
            "darkorange",
            "crimson"
        ]

        self.fig, self.ax = plt.subplots(
            figsize=(13, 9)
        )

        self.fig.subplots_adjust(
            left=0.08,
            right=0.70,
            bottom=0.34,
            top=0.91
        )

        self.fig.suptitle(
            "Multivariate Gaussian Distribution",
            fontsize=18,
            fontweight="bold"
        )

        self.stats_text = self.fig.text(
            0.73,
            0.89,
            "",
            fontsize=10,
            family="monospace",
            verticalalignment="top"
        )

        self.create_widgets()

        self.update_plot()


    def create_widgets(self):

        slider_configs = [
            ("mu_x", "Mean X", -10, 10, 4, 0.1),
            ("mu_y", "Mean Y", -10, 10, 4, 0.1),
            ("sigma_x", "Std X", 0.2, 4, 1, 0.1),
            ("sigma_y", "Std Y", 0.2, 4, 1, 0.1),
            ("rho", "Correlation", -0.99, 0.99, 0, 0.01),
            ("n", "Sample size", 100, 5000, 1000, 100)
        ]

        self.sliders = {}

        for i, config in enumerate(slider_configs):

            name, label, vmin, vmax, initial, step = config

            slider_ax = self.fig.add_axes([
                0.18,
                0.27 - i * 0.042,
                0.55,
                0.023
            ])

            slider = Slider(
                ax=slider_ax,
                label=label,
                valmin=vmin,
                valmax=vmax,
                valinit=initial,
                valstep=step
            )

            slider.on_changed(self.update_plot)

            self.sliders[name] = slider

        # Generate a new random sample.
        resample_ax = self.fig.add_axes([
            0.80, 0.20, 0.14, 0.045
        ])

        self.resample_button = Button(
            resample_ax,
            "Resample"
        )

        self.resample_button.on_clicked(self.resample)

        # Reset all distribution parameters.
        reset_ax = self.fig.add_axes([
            0.80, 0.13, 0.14, 0.045
        ])

        self.reset_button = Button(
            reset_ax,
            "Reset"
        )

        self.reset_button.on_clicked(self.reset)


    def get_parameters(self):

        mu = np.array([
            self.sliders["mu_x"].val,
            self.sliders["mu_y"].val
        ])

        sigma_x = self.sliders["sigma_x"].val
        sigma_y = self.sliders["sigma_y"].val

        rho = self.sliders["rho"].val

        n = int(self.sliders["n"].val)

        cov = covariance_matrix(
            sigma_x,
            sigma_y,
            rho
        )

        return mu, cov, rho, n


    def update_plot(self, _=None):

        mu, cov, rho, n = self.get_parameters()

        samples = gaussian_samples(
            mu,
            cov,
            self.standard_samples[:n]
        )

        distances = mahalanobis_squared(
            samples,
            mu,
            cov
        )

        self.ax.clear()

        # Scatter plot.
        self.ax.scatter(
            samples[:, 0],
            samples[:, 1],
            s=10,
            alpha=0.25,
            color="gray",
            edgecolors="none",
            label="Gaussian samples"
        )

        # Distribution mean.
        self.ax.scatter(
            mu[0],
            mu[1],
            marker="X",
            s=130,
            color="black",
            zorder=5,
            label="Population mean"
        )

        empirical_probabilities = []

        # Construct probability contours.
        for probability, color in zip(
            self.probabilities,
            self.colors
        ):

            ellipse, axis_lengths, eigenvectors = (
                probability_ellipse(
                    mu,
                    cov,
                    probability
                )
            )

            level = chi2.ppf(probability, df=2)

            empirical_probability = np.mean(
                distances <= level
            )

            empirical_probabilities.append(
                empirical_probability
            )

            self.ax.plot(
                ellipse[:, 0],
                ellipse[:, 1],
                color=color,
                linewidth=2,
                label=f"{probability:.0%} probability region"
            )

        # Principal axes of the 95% ellipse.
        _, axis_lengths, eigenvectors = probability_ellipse(
            mu,
            cov,
            0.95
        )

        for i in range(2):

            direction = eigenvectors[:, i]

            endpoint = mu + direction * axis_lengths[i]

            self.ax.annotate(
                "",
                xy=endpoint,
                xytext=mu,
                arrowprops=dict(
                    arrowstyle="->",
                    color="black",
                    linewidth=2
                )
            )

            self.ax.text(
                endpoint[0],
                endpoint[1],
                f" PC{i + 1}",
                fontsize=10,
                fontweight="bold"
            )

        # Exact bounding extents of the 99% ellipse.
        max_level = chi2.ppf(0.99, df=2)

        extents = np.sqrt(
            max_level * np.diag(cov)
        )

        lower = np.minimum(
            samples.min(axis=0),
            mu - extents
        )

        upper = np.maximum(
            samples.max(axis=0),
            mu + extents
        )

        padding = 0.08 * (upper - lower)

        self.ax.set_xlim(
            lower[0] - padding[0],
            upper[0] + padding[0]
        )

        self.ax.set_ylim(
            lower[1] - padding[1],
            upper[1] + padding[1]
        )

        self.ax.set_aspect(
            "equal",
            adjustable="box"
        )

        self.ax.set_xlabel("Random variable X")
        self.ax.set_ylabel("Random variable Y")

        self.ax.set_title(
            f"Bivariate Gaussian | Correlation = {rho:.2f}"
        )

        self.ax.grid(alpha=0.2)

        self.ax.legend(
            loc="upper right",
            fontsize=9
        )

        self.update_statistics(
            mu,
            cov,
            rho,
            samples,
            empirical_probabilities
        )

        self.fig.canvas.draw_idle()


    def update_statistics(
        self,
        mu,
        cov,
        rho,
        samples,
        empirical_probabilities
    ):

        eigenvalues = np.linalg.eigvalsh(cov)[::-1]

        determinant = np.linalg.det(cov)

        condition_number = np.linalg.cond(cov)

        sample_mean = np.mean(samples, axis=0)

        sample_cov = np.cov(samples, rowvar=False)

        peak_density = gaussian_pdf(
            mu.reshape(1, -1),
            mu,
            cov
        )[0]

        statistics = (
            "DISTRIBUTION PARAMETERS\n"
            "-------------------------\n"

            f"Mean X : {mu[0]:8.4f}\n"
            f"Mean Y : {mu[1]:8.4f}\n"
            f"Rho    : {rho:8.4f}\n"
            f"N      : {len(samples):8d}\n\n"

            "POPULATION COVARIANCE\n"
            f"[{cov[0,0]:8.4f} {cov[0,1]:8.4f}]\n"
            f"[{cov[1,0]:8.4f} {cov[1,1]:8.4f}]\n\n"

            "SAMPLE COVARIANCE\n"
            f"[{sample_cov[0,0]:8.4f} "
            f"{sample_cov[0,1]:8.4f}]\n"
            f"[{sample_cov[1,0]:8.4f} "
            f"{sample_cov[1,1]:8.4f}]\n\n"

            "SAMPLE MEAN\n"
            f"[{sample_mean[0]:.4f}, "
            f"{sample_mean[1]:.4f}]\n\n"

            "MATRIX PROPERTIES\n"
            f"Eigenvalue 1 : {eigenvalues[0]:.4f}\n"
            f"Eigenvalue 2 : {eigenvalues[1]:.4f}\n"
            f"Determinant  : {determinant:.4f}\n"
            f"Condition no.: {condition_number:.2f}\n"
            f"Peak density : {peak_density:.4f}\n\n"

            "PROBABILITY COVERAGE\n"
            "Expected    Empirical\n"
        )

        for expected, empirical in zip(
            self.probabilities,
            empirical_probabilities
        ):

            statistics += (
                f"{expected:7.1%}     "
                f"{empirical:7.1%}\n"
            )

        self.stats_text.set_text(statistics)


    def resample(self, _):

        self.standard_samples = (
            self.rng.standard_normal(
                (self.max_samples, 2)
            )
        )

        self.update_plot()


    def reset(self, _):

        for slider in self.sliders.values():

            # Prevent unnecessary intermediate updates.
            slider.eventson = False
            slider.reset()
            slider.eventson = True

        self.update_plot()


def main():

    visualizer = GaussianVisualizer()

    plt.show()


if __name__ == "__main__":
    main()