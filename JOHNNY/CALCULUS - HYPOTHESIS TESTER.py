# import numpy as np
# import pandas as pd
# import seaborn as sns
# #import seaborn.objects as so
# import matplotlib.pyplot as plt
# from matplotlib.ticker import FormatStrFormatter

# def sample(x):
#  boot_indices = np.random.choice(len(x),size=len(x),replace=True)
#  boot_sample = x.iloc[boot_indices]
#  return boot_sample

# def ci(x,var):
#   ci_posv = np.median(sample(x)) + (1.96*((np.std(x))/(np.sqrt(x.shape[0]))))
#   ci_negv = np.median(sample(x)) - (1.96*((np.std(x))/(np.sqrt(x.shape[0]))))
#   if var == "posv":
#     return ci_posv
#   else:
#     return ci_negv 

# def outliers(t,x):
#  Q1 =  np.percentile(x,25)
#  Q2 =  np.percentile(x,75)
#  IQR = Q2 - Q1
#  thres = 1.5*IQR
#  outlier_low = IQR - thres
#  outlier_high = IQR + thres
#  if t == "outlier_high":
#      return outlier_high
#  else:
#      return outlier_low

 
# tips  =  sns.load_dataset("tips").dropna()

# tips_fltrd_SS = tips[tips["smoker"] == "Yes"]

# tips_fltrd_SN = tips[tips["smoker"] == "No"]

# ax = plt.axes()
# samples = [sample(tips_fltrd_SS["tip"]),sample(tips_fltrd_SN["tip"])]
# label = ["TIP BY SMOKER","TIP BY NON SMOKER"]

# for s,b in zip(samples,label):
#  bin_height,bin_edges,_ = ax.hist(x=s,label=b,alpha = .1,edgecolor="black")
#  ax.fill_between(x=bin_edges,y1=0,y2=np.append(bin_height,0),step="post",
#                    where=((bin_edges>=outliers("outlier_high",s)) | (bin_edges <= outliers("outlier_low",s)))
#                                                                  ,alpha=.4,label = "outliers".upper())
#  ax.fill_between(x=bin_edges,y1=0,y2=np.append(bin_height,0),step="post",
#                    where=((bin_edges <= ci(s,"posv")) | (bin_edges <= ci(s,"negv")))
#                                                                  ,alpha=.2,label = "ci".upper(),color="red")

# ax.set_xlabel("TIP GIVEN BY SMOKER VS NON-SMOKER")
# ax.set_ylabel("AMOUNT IN USD $")

# plt.gca().yaxis.set_major_formatter(plt.FormatStrFormatter("$%d"))
# plt.legend()

# plt.show()

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

#generating bootstrap sample from the original data
def bootstrap_sample(x):
    x = np.asarray(x)

    return rng.choice(
        x,
        size=len(x),
        replace=True
    )

#calculating the difference in medians between two samples
def median_difference(x, y):
    return np.median(x) - np.median(y)

#building a distribution of the difference in medians of samples 
def bootstrap_distribution(x, y, n_resamples=10000):
    distribution = np.empty(n_resamples)

    for i in range(n_resamples):
        x_sample = bootstrap_sample(x)
        y_sample = bootstrap_sample(y)

        distribution[i] = median_difference(
            x_sample,
            y_sample
        )

    return distribution

#calculating the confidence interval of the distribution
def confidence_interval(distribution, confidence=0.95):
    alpha = 1 - confidence

    return np.quantile(
        distribution,
        [alpha / 2, 1 - alpha / 2]
    )

#calculating the bounds for outliers in a dataset to use in shading ci part of the histogram
def outlier_bounds(x):
    q1, q3 = np.percentile(x, [25, 75])

    iqr = q3 - q1

    return q1 - 1.5 * iqr, q3 + 1.5 * iqr

tips = sns.load_dataset("tips").dropna()

x = tips.loc[tips["smoker"] == "Yes", "tip"].to_numpy()
y = tips.loc[tips["smoker"] == "No", "tip"].to_numpy()

observed_statistic = median_difference(x, y)

distribution = bootstrap_distribution(x, y)

lower, upper = confidence_interval(distribution)

print("Observed median difference:", observed_statistic)
print("Bootstrap standard error:", np.std(distribution, ddof=1))
print("95% confidence interval:", (lower, upper))

plt.hist(
    distribution,
    bins=40,
    edgecolor="black",
    alpha=0.6
)

plt.axvline(observed_statistic, color="black",
            label="Observed statistic")

plt.axvline(0, color="gray",
            linestyle=":", label="Zero difference")

plt.axvspan(lower, upper, color="green",
            alpha=0.15, label="95% CI")

plt.xlabel("Difference in medians (USD)")
plt.ylabel("Frequency")
plt.title("Bootstrap Distribution of Median Differences")

plt.legend()
plt.tight_layout()
plt.show()

#CALCULUS - HYPOTHESIS TESTER.py