import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# from scipy import stats

tips = sns.load_dataset("tips").dropna()

fig,ax = plt.subplots(1,2)

# print(tips.describe())

tb = tips["total_bill"]

tp = tips["tip"]

sns.scatterplot(ax=ax[1],data=tips,x="total_bill",y="tip",hue="size")
sns.regplot(ax=ax[0],data=tips,x="total_bill",y="tip")

ax[1].set_title(
                "CAUSATION-COFOUNDER-SIZE(REALITY)",
                fontsize="8",
                color ="green"
                )

ax[0].set_title(
               "CORRELATION(what it looks like)",
                fontsize="8",
                color ="red"
)

fig.suptitle(
            "CORRELATION V/S CAUSATION",
              fontsize="12",
                color ="black"
)

# size = tips["size"]

# def reg_line(x,color):
#  mean = np.mean(x)
#  #std err mean std/sqrt(n)
#  sem = stats.sem(x)
#  ci = stats.t.interval(0.95,len(x)-1,loc=mean,scale=sem)
#  plt.plot(x,color=color)
#  plt.fill_between(x,ci[0],ci[1],color=color,alpha = 0.4)

# reg_line(tb,"blue")

# reg_line(tp,"green")

# reg_line(size,"yellow")

plt.show()