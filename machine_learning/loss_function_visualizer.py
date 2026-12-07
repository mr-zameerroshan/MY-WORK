import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from scipy.stats import norm

diamonds = sns.load_dataset("diamonds").dropna()


def mae(xa, xp):
    total = 0

    for a, p in zip(xa, xp, strict=True):
        total += np.abs(a - p)

    return total / len(xa)


def mse(xa, xp):
    total = 0

    for a, p in zip(xa, xp, strict=True):
        total += (a - p)**2

    return total / len(xa)


def huber(xa, xp):
    de = 0.01
    total = 0

    for a, p in zip(xa, xp, strict=True):

        e = np.abs(a - p)

        if e <= de:
            hu = 0.5 * e**2
        else:
            hu = de * (e - 0.5 * de)

        total += hu

    return total / len(xa)


def plot(xa, xp, func, cr):

    xa = np.asarray(xa)
    xp = np.asarray(xp)

    errors = xa - xp

    indices = np.argsort(errors)

    loss = [
        func([a], [p])
        for a, p in zip(xa, xp)
    ]

    plt.plot(
        errors[indices],
        np.array(loss)[indices],
        color=cr,
        label=func.__name__
    )

    plt.xlabel("Residual (Actual - Predicted)")
    plt.ylabel("Loss")
    plt.legend()


def pb_n_mdp(col, n):

    coli = diamonds[col]

    sample = np.random.choice(
        coli,
        size=n,
        replace=True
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

        return pb_list

    def q():

        q_list = []

        var = np.var(sample)
        mean = np.mean(sample)

        # Boundaries between consecutive unique values
        midpoints = (
            uniq_vals[:-1] + uniq_vals[1:]
        ) / 2

        edges = np.concatenate((
            [-np.inf],
            midpoints,
            [np.inf]
        ))

        for a, b in zip(edges[:-1], edges[1:]):

            re = (
                norm.cdf(b, loc=mean, scale=np.sqrt(var))
                - norm.cdf(a, loc=mean, scale=np.sqrt(var))
            )

            q_list.append(re)

        return q_list

    xa = p()
    xp = q()

    plot(xa=xa, xp=xp, func=mae, cr="#040348")

    plot(xa=xa, xp=xp, func=mse, cr="red")

    plot(xa=xa, xp=xp, func=huber, cr="green")

    plt.ylabel("Loss")

    plt.show()


pb_n_mdp("carat", 500)