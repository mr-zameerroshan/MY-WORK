import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("diamonds").dropna()

usd = df["price"].sample(n=80).sort_values().to_numpy()

# print(df.dtypes)


class clustermap:

    def __init__(self, usd):
        self.usd = usd
        self.clusterss = []
        self.active = list(range(len(usd)))

    # Calculating distance matrix
    def dm(self):
        dmi = []

        for p in self.usd:
            a = np.abs(p - self.usd)
            dmi.append(a)

        dmf = np.array(dmi, dtype=float)

        return dmf

    def minio(self, arr, wh):

        # Exclude diagonal and lower triangular elements
        mask = np.triu(
            np.ones(arr.shape, dtype=bool),
            k=1
        )

        # Coordinates of masked elements 
        coords = np.argwhere(mask)

        # Values after filtration
        values = arr[mask]

        min_idx_wrt_values = np.argmin(values)

        og_arr_min_idx = coords[min_idx_wrt_values]

        if   wh == "val":
            return values[min_idx_wrt_values]

        elif wh == "coord":
            return og_arr_min_idx

    def unpack_all(self, obj):

        if isinstance(obj, tuple):
            for item in obj:
                yield from self.unpack_all(item)
        else:
            yield obj

    # Clustering
    def clusters(self, arr):

        mlist = self.clusterss

        r, c = self.minio(arr, "coord")

        # Merge the corresponding clusters
        merged = (self.active[r], self.active[c])

        mlist.append(merged)

        self.active[r] = merged
        self.active.pop(c)

        # Single-linkage distance update
        for i in range(arr.shape[1]):

            arr[r][i] = np.min([
                arr[r][i],
                arr[c][i]
            ])

            arr[i][r] = arr[r][i]

        arr[r][r] = 0

        # Remove merged row and column
        arr = np.delete(arr, c, axis=0)
        arr = np.delete(arr, c, axis=1)

        return arr

    def fit(self):

        arr = self.dm()

        self.active = list(range(len(self.usd)))
        self.clusterss.clear()

        while arr.shape[0] > 1:
            arr = self.clusters(arr)

    def ringa(self, iter):

        mlist = self.clusterss

        o = list(self.unpack_all(mlist[iter]))

        values = self.usd[o]

        return np.min(values), np.max(values)

    def plotting(self, iter):

     self.ax.clear()

     self.ax.scatter(self.usd, self.usd)

     active = list(range(len(self.usd)))

     # Reconstruct the cluster state at this iteration
     for r, c in self.clusterss[:iter + 1]:

        active.remove(r)
        active.remove(c)

        active.append((r, c))

     for cluster in active:

        if isinstance(cluster, tuple):

            o = list(self.unpack_all(cluster))

            values = self.usd[o]

            minimum = np.min(values)
            maximum = np.max(values)

            center = (minimum + maximum) / 2

            radius = (
                np.sqrt(2) * (maximum - minimum) / 2
                + 0.5
            )

            theta = np.linspace(0, 2 * np.pi, 400)

            x = center + radius * np.cos(theta)
            y = center + radius * np.sin(theta)

            self.ax.plot(x, y, color="red")

     self.ax.set_xlim(0, np.max(self.usd) * 1.2)
     self.ax.set_ylim(0, np.max(self.usd) * 1.2)

     self.ax.set_aspect("equal")

     self.ax.set_title(
        f"Iteration: {iter + 1} | Clusters: {len(active)}"
     )


from matplotlib.animation import FuncAnimation

model = clustermap(usd)

model.fit()

model.fig, model.ax = plt.subplots(figsize=(8, 8))

updating = FuncAnimation(
    fig=model.fig,
    func=model.plotting,
    frames=len(model.clusterss),
    interval=1000,
    repeat=False
)

plt.show()
