import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

penguins = sns.load_dataset("penguins").dropna()

fl = penguins["flipper_length_mm"].to_numpy()

h = 3

mu = np.mean(fl)
sigma = np.std(fl)

lo, hi = fl.min(), fl.max()

xc = np.linspace(lo - 4*h, hi + 4*h, 666)


def pk(xi):

    pdf_vals = np.array([])

    for x in xc:

        k = (1 / np.sqrt(2 * np.pi)) * np.exp(
            -np.square((x - xi) / h) / 2
        )

        p_x = np.mean(k) / h

        pdf_vals = np.append(pdf_vals, p_x)

    return pdf_vals


def wpk(xi):

    pdf_vals = np.array([])

    # Target Gaussian density
    p = (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(
        -np.square((xi - mu) / sigma) / 2
    )

    # Uniform proposal density
    q = 1 / (hi - lo)

    # Importance weights
    w = p / q

    for x in xc:

        k = (1 / np.sqrt(2 * np.pi)) * np.exp(
            -np.square((x - xi) / h) / 2
        )

        p_x = np.sum(w * k) / (h * np.sum(w))

        pdf_vals = np.append(pdf_vals, p_x)

    return pdf_vals


# STRATIFIED SAMPLING

sex_m_fl = penguins.loc[
    penguins["sex"] == "Male", "flipper_length_mm"
].to_numpy()

sex_f_fl = penguins.loc[
    penguins["sex"] == "Female", "flipper_length_mm"
].to_numpy()

sample_m = np.random.choice(
    sex_m_fl,
    size=len(sex_m_fl),
    replace=True
)

sample_f = np.random.choice(
    sex_f_fl,
    size=len(sex_f_fl),
    replace=True
)

strata = (
    (len(sex_m_fl) / len(fl)) * pk(sample_m)
    +
    (len(sex_f_fl) / len(fl)) * pk(sample_f)
)


# IMPORTANCE SAMPLING

proposal_sample = np.random.uniform(
    lo, hi,
    size=len(fl)
)

impo = wpk(proposal_sample)


def plotting(data, label):

    plt.plot(xc, data, label=label)


plotting(strata, "Stratified sampling")
plotting(impo, "Importance sampling")

plt.xlabel("Flipper length (mm)")
plt.ylabel("Probability density")

plt.legend()
plt.show()