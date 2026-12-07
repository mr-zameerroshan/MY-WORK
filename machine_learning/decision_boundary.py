# # import numpy as np
# # import matplotlib.pyplot as plt
# # import seaborn as sns
# # from matplotlib.animation import FuncAnimation

# # f1 = np.random.randint(0,10,20)

# # f2 = np.random.randint(0,10,20)

# # x0 = np.stack((f1,f2),axis=1)

# # w = np.array([[0],[0]])
# # b = 0
# # neta = 0.1
# # # bd_list = []

# # class decisionboundaryplotter():


# #     def __init__(self,x):
# #         self.x = x

# #     # def bndry():
     
# #      # def md_p(x,y): 
# #      #    fx = w*x + b
# #      #    c = y*fx    
# #      #    bd_list.append(c)

# #     def bu(self,y):
# #         b += self.neta*y

# #     def wu(self,x,y):
# #         w += self.neta*y*x

# #     def bd(self,x,y):
# #         x2 = (-self.bu(y) - (self.wu(x,y)[0]*x[0]))/ self.wu(x,y)[1]
# #         return x2
    
# #     def mg(self,x,y):
# #         m1 = ((-self.bu(y) - (self.wu(x,y)[0]*x[0]))/ self.wu(x,y)[1]) - 1
# #         m2 = ((-self.bu(y) - (self.wu(x,y)[0]*x[0]))/ self.wu(x,y)[1]) + 1
# #         return m1,m2
        
# #     def sample(x):
# #         return np.random.choice(x,size=1,replace=False) 

# #     def Plot(self,x,y):
# #       ax,fig = plt.subplots()
# #       fig.set_xlim(-12,12)
# #       fig.set_ylim(-12,12)
# #       ax.plot(x[0],self.bd(x,y),color="red")
# #       ax.plot(x[0],self.bd(x,y)+1,color="black",linestyle="--") 
# #       ax.plot(x[0],self.bd(x,y)-1,color="black",linestyle="--")
# #       fig.fill_between(x,self.mg(x,y)[0],self.mg(x,y)[1])
# #       ax.scatter(self.sample(f1),self.sample(f2))
    
# #     updating = FuncAnimation(
# #                              fig = plt.gcf(),
# #                              func = Plot,
# #                              frames =  x0.shape[0] - 1
# #      )
    
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

f1 = np.random.randint(0, 10, 20)
f2 = np.random.randint(0, 10, 20)

x0 = np.stack((f1, f2), axis=1)

# Generate class labels
y0 = np.where(f1 + f2 >= 9, 1, -1)

w = np.array([0.0, 0.0])
b = 0.0
neta = 0.1


class decisionboundaryplotter:

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.w = w.copy()
        self.b = b
        self.neta = neta

        self.fig, self.ax = plt.subplots()

        self.indices = np.concatenate([
            np.random.permutation(len(x))
            for _ in range(20)
        ])

        self.last_frame = -1

    # Bias update
    def bu(self, y):
        self.b += self.neta * y

    # Weight update
    def wu(self, x, y):
        self.w += self.neta * y * x

    # Decision boundary
    def bd(self, x):
        return (-self.b - self.w[0] * x) / self.w[1]

    # Functional margins
    def mg(self, x):
        m1 = (-1 - self.b - self.w[0] * x) / self.w[1]
        m2 = (1 - self.b - self.w[0] * x) / self.w[1]

        return m1, m2

    # Sample corresponding features and label
    def sample(self, frame):
        idx = self.indices[frame]

        return self.x[idx], self.y[idx]

    def Plot(self, frame):

        x, y = self.sample(frame)

        # Update only for a nonpositive signed score
        if frame != self.last_frame:

            if y * (np.dot(self.w, x) + self.b) <= 0:
                self.wu(x, y)
                self.bu(y)

            self.last_frame = frame

        self.ax.clear()

        self.ax.set_xlim(-1, 11)
        self.ax.set_ylim(-1, 11)

        xc = np.linspace(-1, 11, 100)

        # Decision boundary and margins
        if self.w[1] != 0:

            self.ax.plot(
                xc, self.bd(xc),
                color="red",
                label="Decision boundary"
            )

            m1, m2 = self.mg(xc)

            self.ax.plot(
                xc, m1,
                color="black",
                linestyle="--"
            )

            self.ax.plot(
                xc, m2,
                color="black",
                linestyle="--"
            )

            self.ax.fill_between(
                xc, m1, m2,
                alpha=0.15
            )

        # Handle vertical decision boundaries
        elif self.w[0] != 0:

            self.ax.axvline(
                -self.b / self.w[0],
                color="red",
                label="Decision boundary"
            )

            self.ax.axvline(
                (-1 - self.b) / self.w[0],
                linestyle="--",
                color="black"
            )

            self.ax.axvline(
                (1 - self.b) / self.w[0],
                linestyle="--",
                color="black"
            )

        # Plot both classes
        self.ax.scatter(
            self.x[self.y == 1, 0],
            self.x[self.y == 1, 1],
            color="orange",
            label="Class +1"
        )

        self.ax.scatter(
            self.x[self.y == -1, 0],
            self.x[self.y == -1, 1],
            color="blue",
            label="Class -1"
        )

        # Highlight current observation
        self.ax.scatter(
            x[0], x[1],
            s=150,
            facecolors="none",
            edgecolors="black"
        )

        self.ax.set_title(
            f"Decision Boundary | Step {frame + 1}"
        )

        self.ax.set_xlabel("Feature 1")
        self.ax.set_ylabel("Feature 2")
        self.ax.set_aspect("equal")
        self.ax.legend()
        self.ax.grid(alpha=0.2)


plotter = decisionboundaryplotter(x0, y0)

updating = FuncAnimation(
    fig=plotter.fig,
    func=plotter.Plot,
    frames=len(plotter.indices),
    interval=100,
    repeat=False,
    init_func=lambda: ()
)

plt.show()

# import numpy as np
# import matplotlib.pyplot as plt

# from matplotlib.animation import FuncAnimation
# from dataclasses import dataclass


# @dataclass
# class TrainingStep:
#     w: np.ndarray
#     b: float
#     epoch: int
#     sample_index: int | None
#     updated: bool
#     accuracy: float
#     updates: int


# def generate_data(seed=42):
#     """Generate balanced, linearly separable observations."""

#     rng = np.random.default_rng(seed)

#     grid = np.array([
#         (i, j)
#         for i in range(10)
#         for j in range(10)
#     ], dtype=float)

#     # Ground-truth separating boundary:
#     # x1 + x2 - 9 = 0
#     score = grid[:, 0] + grid[:, 1] - 9

#     negative = grid[score <= -2]
#     positive = grid[score >= 2]

#     X = np.vstack((
#         negative[
#             rng.choice(len(negative), 10, replace=False)
#         ],

#         positive[
#             rng.choice(len(positive), 10, replace=False)
#         ]
#     ))

#     y = np.repeat([-1, 1], 10)

#     order = rng.permutation(len(X))

#     return X[order], y[order]


# class Perceptron:

#     def __init__(
#         self,
#         learning_rate=0.1,
#         max_epochs=50,
#         seed=42
#     ):

#         self.learning_rate = learning_rate
#         self.max_epochs = max_epochs
#         self.seed = seed


#     def decision_function(self, X):
#         """Calculate the linear classifier score."""

#         return X @ self.w + self.b


#     def predict(self, X):
#         """Convert classifier scores into class labels."""

#         scores = self.decision_function(X)

#         return np.where(scores >= 0, 1, -1)


#     def fit(self, X, y):
#         """Train the perceptron and record its parameter history."""

#         self.w = np.zeros(X.shape[1], dtype=float)

#         self.b = 0.0

#         self.history = []

#         self.epoch_updates = []

#         self.converged = False

#         rng = np.random.default_rng(self.seed)

#         updates = 0

#         def record(epoch, index=None, updated=False):

#             accuracy = np.mean(
#                 self.predict(X) == y
#             )

#             self.history.append(
#                 TrainingStep(
#                     w=self.w.copy(),
#                     b=float(self.b),
#                     epoch=epoch,
#                     sample_index=index,
#                     updated=updated,
#                     accuracy=float(accuracy),
#                     updates=updates
#                 )
#             )

#         # Record the initial untrained state.
#         record(epoch=0)

#         for epoch in range(1, self.max_epochs + 1):

#             mistakes = 0

#             # Shuffle the observations each epoch.
#             indices = rng.permutation(len(X))

#             for i in indices:

#                 score = self.decision_function(X[i])

#                 signed_score = y[i] * score

#                 updated = bool(signed_score <= 0)

#                 if updated:

#                     self.w += (
#                         self.learning_rate
#                         * y[i]
#                         * X[i]
#                     )

#                     self.b += (
#                         self.learning_rate * y[i]
#                     )

#                     mistakes += 1

#                     updates += 1

#                 record(epoch, i, updated)

#             self.epoch_updates.append(mistakes)

#             # Stop after a complete epoch without updates.
#             if mistakes == 0:

#                 self.converged = True

#                 break

#         return self


# def draw_boundary(ax, w, b, level=0, **kwargs):
#     """Draw the line w1*x1 + w2*x2 + b = level."""

#     # No unique decision line when both weights are zero.
#     if np.all(w == 0):
#         return

#     # Choose the more numerically stable denominator.
#     if abs(w[1]) >= abs(w[0]):

#         x1 = np.array(ax.get_xlim())

#         x2 = (
#             level - b - w[0] * x1
#         ) / w[1]

#     else:

#         x2 = np.array(ax.get_ylim())

#         x1 = (
#             level - b - w[1] * x2
#         ) / w[0]

#     ax.plot(x1, x2, **kwargs)


# def animate_training(X, y, model):

#     fig, (ax, ax_history) = plt.subplots(
#         1, 2,
#         figsize=(12, 6),
#         layout="constrained"
#     )

#     # Evaluation grid for classification regions.
#     grid = np.linspace(-1, 10, 150)

#     X1, X2 = np.meshgrid(grid, grid)

#     points = np.column_stack((
#         X1.ravel(),
#         X2.ravel()
#     ))

#     accuracies = np.array([
#         step.accuracy
#         for step in model.history
#     ]) * 100

#     def update(frame):

#         state = model.history[frame]

#         w = state.w
#         b = state.b

#         ax.clear()
#         ax_history.clear()

#         ax.set(
#             xlim=(-1, 10),
#             ylim=(-1, 10),
#             xlabel="Feature 1",
#             ylabel="Feature 2",
#             title=f"Epoch {state.epoch} | Step {frame}"
#         )

#         ax.set_aspect(
#             "equal",
#             adjustable="box"
#         )

       
#         # Classification regions
       

#         if np.any(w != 0):

#             scores = (
#                 points @ w + b
#             ).reshape(X1.shape)

#             predictions = (scores >= 0).astype(int)

#             ax.contourf(
#                 X1,
#                 X2,
#                 predictions,
#                 levels=[-0.5, 0.5, 1.5],
#                 colors=["tab:blue", "tab:orange"],
#                 alpha=0.13
#             )

#             # Decision boundary
#             draw_boundary(
#                 ax, w, b,
#                 level=0,
#                 color="black",
#                 linewidth=2,
#                 label="Decision boundary"
#             )

#             # Functional margin lines
#             draw_boundary(
#                 ax, w, b,
#                 level=1,
#                 color="gray",
#                 linestyle="--",
#                 label="Score = ±1"
#             )

#             draw_boundary(
#                 ax, w, b,
#                 level=-1,
#                 color="gray",
#                 linestyle="--"
#             )

       
#         # Plot the two classes
       

#         for label, color in [
#             (-1, "tab:blue"),
#             (1, "tab:orange")
#         ]:

#             group = X[y == label]

#             ax.scatter(
#                 group[:, 0],
#                 group[:, 1],
#                 c=color,
#                 edgecolors="black",
#                 label=f"Class {label:+d}",
#                 zorder=3
#             )

       
#         # Highlight the current training observation
       

#         if state.sample_index is not None:

#             observation = X[state.sample_index]

#             ax.scatter(
#                 observation[0],
#                 observation[1],
#                 s=180,
#                 facecolors="none",
#                 edgecolors=(
#                     "red" if state.updated else "green"
#                 ),
#                 linewidths=2,
#                 zorder=5,
#                 label=(
#                     "Updated"
#                     if state.updated
#                     else "No update"
#                 )
#             )

#         ax.grid(alpha=0.2)

#         ax.legend(
#             loc="upper right",
#             fontsize=8
#         )

       
#         # Training accuracy history
       

#         ax_history.plot(
#             np.arange(frame + 1),
#             accuracies[:frame + 1],
#             color="tab:blue"
#         )

#         ax_history.set(
#             xlim=(0, max(1, len(model.history) - 1)),
#             ylim=(0, 105),
#             xlabel="Training step",
#             ylabel="Training accuracy (%)",
#             title="Learning Progress"
#         )

#         ax_history.grid(alpha=0.2)

       
#         # Model diagnostics
       

#         weight_norm = np.linalg.norm(w)

#         width = (
#             f"{2 / weight_norm:.3f}"
#             if weight_norm > 0
#             else "Undefined"
#         )

#         information = (
#             f"w = [{w[0]:.3f}, {w[1]:.3f}]\n"
#             f"b = {b:.3f}\n"
#             f"Updates = {state.updates}\n"
#             f"Accuracy = {state.accuracy:.1%}\n"
#             f"Score-band width = {width}"
#         )

#         ax_history.text(
#             0.03,
#             0.05,
#             information,
#             transform=ax_history.transAxes,
#             verticalalignment="bottom",
#             bbox=dict(
#                 facecolor="white",
#                 alpha=0.85
#             )
#         )

#         # Display the final training status.
#         if frame == len(model.history) - 1:

#             ax_history.set_title(
#                 "Converged"
#                 if model.converged
#                 else "Epoch Limit Reached"
#             )

#     animation = FuncAnimation(
#         fig=fig,
#         func=update,
#         frames=len(model.history),
#         init_func=lambda: update(0),
#         interval=150,
#         repeat=False,
#         blit=False
#     )

#     return animation


# def main():

#     X, y = generate_data(seed=42)

#     model = Perceptron(
#         learning_rate=0.1,
#         max_epochs=50,
#         seed=42
#     )

#     model.fit(X, y)

#     predictions = model.predict(X)

#     accuracy = np.mean(predictions == y)

#     print("\nTRAINING RESULTS")
#     print("-------------------------")

#     print("Final weights:", model.w)
#     print("Final bias:", model.b)

#     print("Epochs:", len(model.epoch_updates))
#     print("Updates:", sum(model.epoch_updates))

#     print("Converged:", model.converged)

#     print(f"Training accuracy: {accuracy:.2%}")

#     print("\nUpdates per epoch:")
#     print(model.epoch_updates)

#     # Retain the animation reference.
#     animation = animate_training(X, y, model)

#     plt.show()


# if __name__ == "__main__":
#     main()