import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import norm
from scipy import stats
from matplotlib.widgets import Slider

penguins = sns.load_dataset("penguins").dropna()

bm = penguins["body_mass_g"].to_numpy()

fig, ax = plt.subplots()

fig.subplots_adjust(bottom=0.2)


# Calculating confidence intervals
def ci(n, data, mu, sigma):

    # Analytical Z confidence interval
    up_bound = mu + 1.96 * (sigma / np.sqrt(n))
    lo_bound = mu - 1.96 * (sigma / np.sqrt(n))

    # In-built Student's t confidence interval
    ci = stats.t.interval(
        confidence=0.95,
        df=len(data) - 1,
        loc=np.mean(data),
        scale=stats.sem(data)
    )

    # Bootstrap resampling
    boot_sample = np.random.choice(
        data,
        size=(2000, n),
        replace=True
    )

    boot_means = np.mean(boot_sample, axis=1)

    boot_ci = np.percentile(
        boot_means,
        [2.5, 97.5]
    )

    return (lo_bound, up_bound), ci, boot_ci, boot_means


def plotting(n):

    n = int(n)

    # Draw observations from the empirical population
    sample = np.random.choice(
        bm,
        size=n,
        replace=True
    )

    mean = np.mean(sample)

    sigma = np.std(bm)

    se = sigma / np.sqrt(n)

    (lo_a, up_a), (lo_b, up_b), (lo_c, up_c), boot_means = ci(
        n, sample, mean, sigma
    )

    x = np.linspace(
        mean - 4 * se,
        mean + 4 * se,
        777
    )

    dist = norm.pdf(
        x,
        loc=mean,
        scale=se
    )

    ax.clear()

    # Bootstrap sampling distribution
    ax.hist(
        boot_means,
        bins=30,
        density=True,
        alpha=0.3,
        label="Bootstrap means"
    )

    # Analytical sampling distribution
    ax.plot(
        x,
        dist,
        color="black",
        label="Normal approximation"
    )

    def fill(x, lo_val, up_val, col, al, label):

        ax.fill_between(
            x,
            0,
            dist,
            where=((x >= lo_val) & (x <= up_val)),
            color=col,
            alpha=al,
            label=label
        )

        ax.axvline(
            lo_val,
            color=col,
            linestyle="--"
        )

        ax.axvline(
            up_val,
            color=col,
            linestyle="--"
        )

    fill(x, lo_a, up_a, "blue", 0.15, "Z CI")

    fill(x, lo_b, up_b, "red", 0.15, "Student's t CI")

    fill(x, lo_c, up_c, "green", 0.15, "Bootstrap CI")

    ax.set_xlabel("Sample mean (grams)")
    ax.set_ylabel("Probability density")

    ax.set_title(f"Confidence Intervals | n = {n}")

    ax.legend()

    fig.canvas.draw_idle()


slider = Slider(
    fig.add_axes([0.2, 0.06, 0.6, 0.04]),
    label="Sample size",
    valmin=66,
    valinit=166,
    valmax=666,
    valstep=1
)


def update_plot_sl(n):
    plotting(n)


slider.on_changed(update_plot_sl)

plotting(slider.val)

plt.show()