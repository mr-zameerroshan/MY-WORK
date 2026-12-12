import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from matplotlib.animation import FuncAnimation
import pandas as pd

fig, ax = plt.subplot_mosaic(
    [["left"], ["right"]],
    figsize=(9, 8)
)

outcomes = [0, 1]
evidence = ["sunny", "rainy", "snowy"]


def df():
    badminton = pd.DataFrame({
        "playono": np.random.choice(
            outcomes, size=66, replace=True
        ),
        "weather": np.random.choice(
            evidence, size=66, replace=True
        )
    })

    return badminton


dfi = df()
x = dfi["playono"]


class comm:

    def __init__(self, S):
        self.S = S

    @staticmethod
    def p(x):
        _, counts = np.unique(x, return_counts=True)

        return counts / len(x) if len(x) else np.array([])


class Node:

    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class infogain(comm):

    def __init__(self, S, slft, srght):

        super().__init__(S)

        self.slft = slft
        self.srght = srght

        self.ig = self.ig_()

    def __call__(self):
        return self.slft, self.srght

    def ig_(self):

        return (
            self.H(self.p(self.S))
            -
            (
                len(self.slft)
                * self.H(self.p(self.slft["playono"]))
                +
                len(self.srght)
                * self.H(self.p(self.srght["playono"]))
            ) / len(self.S)
        )

    @staticmethod
    def H(p):

        p = np.asarray(p)
        p = p[p > 0]

        Hi = -np.sum(p * np.log(p))

        return Hi

    @staticmethod
    def tstar(ig_objs):

        t = np.argmax([obj.ig for obj in ig_objs])

        return t


def child(x):

    S = x["playono"]

    leaf = Node(
        "Play" if S.mean() > 0.5 else "Do not play"
    )

    t = x["weather"].unique()

    if len(t) < 2 or S.nunique() == 1:
        return leaf

    ig_objs = []

    for weather in t:

        sl = x[x["weather"] == weather]
        sr = x[x["weather"] != weather]

        ig_objs.append(
            infogain(S, slft=sl, srght=sr)
        )

    t_star = infogain.tstar(ig_objs)

    chidl = ig_objs[t_star]

    if chidl.ig <= 1e-12:
        return leaf

    sl, sr = chidl()

    root = Node(
        val=f"{t[t_star]}?",
        left=school(sl),
        right=school(sr)
    )

    return root


def school(prev_child=None):

    if prev_child is None:
        prev_child = dfi

    current_child = child(prev_child)

    return current_child


def layout_o_tree(node, x=0, y=0, dx=4, pos=None):

    if pos is None:
        pos = {}

    pos[node] = (x, -y)

    if node.left:
        layout_o_tree(
            node=node.left,
            x=x-dx,
            y=y+2.5,
            dx=dx/2,
            pos=pos
        )

    if node.right:
        layout_o_tree(
            node=node.right,
            x=x+dx,
            y=y+2.5,
            dx=dx/2,
            pos=pos
        )

    return pos


root = school()

pos = layout_o_tree(root)

txts = []
elips = []


def draw_elivess(frame):

    ax["left"].clear()

    txts.clear()
    elips.clear()

    ax["left"].set_xlim(-8.5, 8.5)
    ax["left"].set_ylim(-6.3, 1.1)
    ax["left"].set_title("Information-gain tree")
    ax["left"].axis("off")

    visible = dict(list(pos.items())[:frame])

    for node, (x, y) in visible.items():

        for branch, label in [
            (node.left, "Yes"),
            (node.right, "No")
        ]:

            if branch in visible:

                bx, by = pos[branch]

                ax["left"].annotate(
                    text="",
                    xy=(bx, by+0.7),
                    xytext=(x, y-0.7),
                    arrowprops=dict(
                        arrowstyle="fancy",
                        color="red",
                        lw=2,
                        shrinkA=0,
                        shrinkB=0,
                        connectionstyle="arc3,rad=0.2"
                    )
                )

                ax["left"].text(
                    (x+bx)/2,
                    (y+by)/2,
                    label,
                    fontsize=9
                )

        elipse = Ellipse(
            (x, y),
            width=3.5,
            height=1.4,
            facecolor="lightblue",
            edgecolor="black"
        )

        elps = ax["left"].add_patch(elipse)

        txt = ax["left"].text(
            x, y, node.val,
            ha="center",
            va="center",
            fontsize=10
        )

        txts.append(txt)
        elips.append(elps)

    return txts + elips


p = np.linspace(0, 1, 100)

ax["right"].plot(
    p,
    [infogain.H([v, 1-v]) for v in p]
)

ax["right"].set(
    xlabel="Probability of playing",
    ylabel="Entropy (nats)",
    title="Binary entropy"
)

fig.tight_layout()

updating = FuncAnimation(
    fig,
    draw_elivess,
    frames=range(1, len(pos)+1),
    interval=700,
    repeat=False
)

plt.show()
