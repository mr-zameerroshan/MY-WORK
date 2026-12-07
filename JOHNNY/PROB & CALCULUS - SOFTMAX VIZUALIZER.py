import numpy as np
import matplotlib.pyplot as plt

f1 = np.random.randint(0, 10, 20)

f2 = np.random.randint(0, 10, 20)

x0 = np.stack((f1, f2), axis=1)

y0 = np.where(f1 + f2 >= 9, 1, -1)

w = np.array([0.0, 0.0])
b = 0.0
neta = 0.1


class softmaxvizualizer:

    def __init__(self, x):
        self.x = x
        self.w = w.copy()
        self.b = b
        self.neta = neta

    def bu(self, y):
        self.b += self.neta * y

    def wu(self, x, y):
        self.w += self.neta * y * x

    def bd(self, x):
        if self.w[1] != 0:
            return (-self.b - self.w[0] * x) / self.w[1]

    def sample(self, x):
        return x[np.random.choice(len(x))]

    def soffy(self, z_1, z_2):

        z_max = np.maximum(z_1, z_2)

        val = np.exp(z_1 - z_max) / (
            np.exp(z_1 - z_max) + np.exp(z_2 - z_max)
        )

        return val

    def Plot(self, x, y):

        fig, ax = plt.subplots()

        ax.set_xlim(0, 9)
        ax.set_ylim(0, 1.05)

        z_1 = self.w[0] * x + self.w[1] * y + self.b
        z_2 = 0

        ax.plot(
            x,
            self.soffy(z_1, z_2),
            label="Class +1"
        )

        ax.plot(
            x,
            self.soffy(z_2, z_1),
            label="Class -1"
        )

        ax.set_xlabel("Feature 1")
        ax.set_ylabel("Probability")
        ax.legend()

        plt.show()


model = softmaxvizualizer(x0)

# Perceptron weight and bias updates
for _ in range(20):
    for x, y in zip(x0, y0):

        if y * (np.dot(model.w, x) + model.b) <= 0:
            model.wu(x, y)
            model.bu(y)


xc = np.linspace(0, 9, 200)

model.Plot(xc, model.sample(x0)[1])