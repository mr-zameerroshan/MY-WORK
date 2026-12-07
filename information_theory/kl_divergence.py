import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from matplotlib.widgets import Slider
from scipy.stats import norm

tips = sns.load_dataset("tips").dropna()

bill = tips["total_bill"]
tip = tips["tip"]

fig, ax = plt.subplots()

fig.subplots_adjust(bottom=0.2)


def kl_div(col, n):

    n = int(n)

    sample = np.random.choice(
        col, size=n, replace=True
    )

    uniq_vals, counts = np.unique(
        sample,
        return_counts=True
    )

    def p():

        pb_list = []

        dict_e_valncount = dict()

        for uv, cou in zip(uniq_vals, counts):
            dict_e_valncount[uv] = cou

        for key in dict_e_valncount.keys():

            count = dict_e_valncount[key]

            prob = count / len(sample)

            pb_list.append(prob)

        return np.array(pb_list)

    def q():

        q_list = []

        var = np.var(sample)
        mean = np.mean(sample)

        midpoints = (
            uniq_vals[:-1] + uniq_vals[1:]
        ) / 2

        edges = np.concatenate((
            [-np.inf],
            midpoints,
            [np.inf]
        ))

        for a, b in zip(edges[:-1], edges[1:]):

            if a >= mean:
                re = (
                    norm.sf(a, loc=mean, scale=np.sqrt(var))
                    - norm.sf(b, loc=mean, scale=np.sqrt(var))
                )
            else:
                re = (
                    norm.cdf(b, loc=mean, scale=np.sqrt(var))
                    - norm.cdf(a, loc=mean, scale=np.sqrt(var))
                )

            q_list.append(re)

        return np.array(q_list)

    def f():

        return p_vals * np.log(p_vals / q_vals)

    def plot():

        ax.clear()

        ax.plot(
            uniq_vals,
            f(),
            label="KL contribution"
        )

        ax.plot(
            uniq_vals,
            q_vals,
            label="Gaussian probability"
        )

        ax.fill_between(
            uniq_vals,
            p_vals,
            q_vals,
            color="red",
            alpha=0.4,
            label="Difference between P and Q"
        )

        ax.set_title(
            f"KL Divergence = {np.sum(f()):.6f} | n = {n}"
        )

        ax.legend()

        fig.canvas.draw_idle()

    # Handle samples with zero variance
    if np.var(sample) == 0:

        ax.clear()
        ax.set_title("Gaussian variance is zero")
        fig.canvas.draw_idle()

        return

    p_vals = p()
    q_vals = q()

    plot()


slider = Slider(
    ax=fig.add_axes([0.2, 0.06, 0.6, 0.04]),
    label="Sample size",
    valmin=1,
    valmax=1000,
    valinit=500,
    valstep=1
)


def slider_update(val):

    kl_div(tip, val)


slider.on_changed(slider_update)

kl_div(tip, 500)

plt.show()