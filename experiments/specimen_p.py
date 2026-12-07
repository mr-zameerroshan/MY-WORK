import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

from scipy.stats import rankdata
from matplotlib.ticker import FormatStrFormatter

tips = sns.load_dataset("tips").dropna()

tips_fltrd_SS = tips[tips["smoker"] == "Yes"]

tips_fltrd_SN = tips[tips["smoker"] == "No"]


def sample(x):

    boot_indices = np.random.choice(
        len(x),
        size=len(x),
        replace=True
    )

    boot_sample = x.iloc[boot_indices]

    return boot_sample


# RANKS
def ranks(x):

    com_data = np.hstack((
        tips_fltrd_SS["tip"],
        tips_fltrd_SN["tip"]
    ))

    com_data_ranks = rankdata(com_data)

    ranked_SS = com_data_ranks[:len(tips_fltrd_SS)]

    ranked_SN = com_data_ranks[len(tips_fltrd_SS):]

    if x == "SS":
        return ranked_SS
    else:
        return ranked_SN


print(ranks("SS"))
print(ranks("SN"))


def ci(x):

    boot_medians = []

    for i in range(2000):

        boot_medians.append(
            np.median(sample(x))
        )

    ci_negv, ci_posv = np.percentile(
        boot_medians,
        [2.5, 97.5]
    )

    return ci_negv, ci_posv


def outliers(t, x):

    Q1 = np.percentile(x, 25)
    Q2 = np.percentile(x, 75)

    IQR = Q2 - Q1

    thres = 1.5 * IQR

    outlier_low = Q1 - thres
    outlier_high = Q2 + thres

    if t == "outlier_high":
        return outlier_high
    else:
        return outlier_low


ax = plt.axes()

samples = [
    tips_fltrd_SS["tip"],
    tips_fltrd_SN["tip"]
]

label = [
    "TIP BY SMOKER",
    "TIP BY NON SMOKER"
]

cols = ["tab:blue", "tab:orange"]

bins = np.histogram_bin_edges(
    tips["tip"],
    bins=20
)


for s, b, col in zip(samples, label, cols):

    bin_height, bin_edges, _ = ax.hist(
        x=s,
        bins=bins,
        label=b,
        alpha=0.2,
        edgecolor="black",
        color=col
    )

    # Outlier boundaries
    lower = outliers("outlier_low", s)
    upper = outliers("outlier_high", s)

    bin_centers = (
        bin_edges[:-1] + bin_edges[1:]
    ) / 2

    mask = (
        (bin_centers > upper)
        | (bin_centers < lower)
    )

    ax.fill_between(
        x=bin_edges,
        y1=0,
        y2=np.append(
            np.where(mask, bin_height, 0),
            0
        ),
        step="post",
        alpha=0.4,
        color=col
    )

    # Bootstrap confidence interval of median
    ci_negv, ci_posv = ci(s)

    ax.axvspan(
        ci_negv,
        ci_posv,
        alpha=0.2,
        color=col,
        label=f"{b} - MEDIAN CI"
    )


ax.set_xlabel("TIP AMOUNT (USD)")

ax.set_ylabel("FREQUENCY")

ax.xaxis.set_major_formatter(
    FormatStrFormatter("$%.2f")
)

plt.legend()

plt.show()