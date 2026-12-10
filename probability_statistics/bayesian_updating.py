import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import RadioButtons


# PRIOR
class Beta():
 n_hds = 0
 n_tls = 0
 lines = []

 def __init__(self):
    pass

 def __call__(self,frame):

    self.line.set_ydata(
        (1-frame)*self.previous + frame*self.target
    )

    return (self.line,)

 @classmethod
 def mathematician(cls,prior):

     self = cls()

     self.prior = self.posterior(prior, cls.n_hds, cls.n_tls)

     self.plotting(P0, self.prior(P0))

     return self

 def likelihood(self, P0,a,b):
    return (P0**a) * ((1-P0)**b)

 def prior(self, P0):
    return 1

 def posterior(self, prior,a,b):

    from scipy.integrate import quad

    denominator = quad(
        lambda p: self.likelihood(p,a,b) * prior(p),
        0, 1
    )[0]

    def future_prior(P0):
        return self.likelihood(P0,a,b) * prior(P0) / denominator

    return future_prior

 def plotting(self,x,posterior):

   self.target = posterior

   self.previous = (
       Beta.lines[-1].get_ydata().copy()
       if Beta.lines else posterior.copy()
   )

   cmap = plt.cm.Blues

   self.line, = main_ax.plot(x, self.previous, lw=2)

   Beta.lines.append(self.line)

   alphas = (
       np.linspace(0.1, 1.0, len(Beta.lines))
       if len(Beta.lines) > 1 else [1.0]
   )

   colors = (
       np.linspace(0.35, 0.95, len(Beta.lines))
       if len(Beta.lines) > 1 else [0.95]
   )

   for i, y in enumerate(Beta.lines):
         y.set_alpha(alphas[i])
         y.set_color(cmap(colors[i]))

   main_ax.set_ylim(
       0,
       1.1 * max(
           np.max(self.target),
           *(np.max(y.get_ydata()) for y in Beta.lines)
       )
   )

   main_ax.set_xlabel("Probability of Heads(p0)")
   main_ax.set_ylabel("Probability Density")


# C / T
flips_ = [0,1]

P0 = np.linspace(0,1,100)

fig, main_ax = plt.subplots()
fig.subplots_adjust(left=0.25)

main_ax.set_xlim(0,1)

# Plot initial uniform prior
Beta().plotting(P0, np.ones_like(P0))

radio_ax = plt.axes([0.05, 0.7, 0.15, 0.15])

radio = RadioButtons(radio_ax, ('Heads', 'Tails'))

upading = None
obj = None


def update(label):

    global upading, obj

    if upading is not None:
        if upading.event_source is not None:
            upading.event_source.stop()

        obj(1.0)

    if label == 'Heads':
        Beta.n_hds += 1
    else:
        Beta.n_tls += 1

    obj = Beta.mathematician(Beta().prior)

    upading = FuncAnimation(
                        fig,
                        obj,
                        frames=np.linspace(0,1,31),
                        interval=30,
                        repeat=False
                        )

    fig.canvas.draw_idle()


radio.on_clicked(update)

plt.show()
