import numpy as np
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as colors

from scipy.integrate import quad


def f(x):
    return np.sin(x)


def df(x):
    return np.cos(x)


def riemann_sum(func, a, b, n, method="midpoint"):
    if n < 1:
        raise ValueError("n must be positive")

    if b <= a:
        raise ValueError("b must be greater than a")

    edges = np.linspace(a, b, n + 1)
    dx = (b - a) / n

    offsets = {
        "left": 0.0,
        "midpoint": 0.5,
        "right": 1.0
    }

    if method not in offsets:
        raise ValueError(f"Unknown method: {method}")

    points = edges[:-1] + offsets[method] * dx

    heights = func(points)
    areas = heights * dx

    return edges, points, heights, areas


def convergence_analysis(func, a, b, n_values):
    reference, _ = quad(func, a, b)

    errors = {}

    for method in ("left", "midpoint", "right"):
        method_errors = []

        for n in n_values:
            _, _, _, areas = riemann_sum(
                func, a, b, n, method
            )

            approximation = np.sum(areas)

            error = np.abs(reference - approximation)

            method_errors.append(error)

        errors[method] = np.array(method_errors)

    return errors


def visualize(func, derivative, a, b, n,
              method="midpoint"):

    edges, points, heights, areas = riemann_sum(
        func, a, b, n, method
    )

    dx = (b - a) / n

    xc = np.linspace(a, b, 500)

    approximation = np.sum(areas)

    reference, quad_error = quad(func, a, b)

    absolute_error = np.abs(
        reference - approximation
    )

    cumulative = np.concatenate(
        ([0], np.cumsum(areas))
    )

    reference_cumulative = np.array([
        quad(func, a, t)[0] for t in xc
    ])

    # Derivative magnitude controls rectangle colour.
    slopes = np.abs(derivative(points))

    norm = colors.Normalize(
        vmin=0,
        vmax=max(np.max(np.abs(derivative(xc))), 1e-12)
    )

    cmap = plt.get_cmap("viridis")
    rectangle_colors = cmap(norm(slopes))

    fig, ax = plt.subplots(
        1, 3,
        figsize=(17, 5),
        layout="constrained"
    )

    # Plot 1: Riemann sum rectangles
    ax[0].plot(
        xc, func(xc),
        color="black",
        linewidth=2,
        label="Integrand"
    )

    ax[0].bar(
        edges[:-1],
        height=heights,
        width=dx,
        align="edge",
        color=rectangle_colors,
        edgecolor="black",
        alpha=0.6
    )

    ax[0].scatter(
        points, heights,
        color="black",
        s=12,
        label="Evaluation points"
    )

    ax[0].set_title(
        f"{method.capitalize()} Riemann Sum\n"
        f"n = {n}, Integral = {approximation:.6f}"
    )

    ax[0].set_xlabel("x")
    ax[0].set_ylabel("f(x)")
    ax[0].legend()

    sm = cm.ScalarMappable(
        cmap=cmap,
        norm=norm
    )

    fig.colorbar(
        sm,
        ax=ax[0],
        label="Derivative magnitude |f'(x)|"
    )

    # Plot 2: Cumulative numerical integration
    ax[1].plot(
        xc,
        reference_cumulative,
        label="SciPy quadrature",
        linewidth=2
    )

    ax[1].plot(
        edges,
        cumulative,
        marker="o",
        markersize=3,
        linestyle="--",
        label="Cumulative Riemann sum"
    )

    ax[1].set_title("Accumulated Integral")
    ax[1].set_xlabel("x")
    ax[1].set_ylabel("F(x)")
    ax[1].legend()

    # Plot 3: Convergence analysis
    n_values = 2 ** np.arange(2, 11)

    errors = convergence_analysis(
        func, a, b, n_values
    )

    styles = {
    "left": "-",
    "right": "--",
    "midpoint": ":"
  }

    for name, values in errors.items():
      ax[2].loglog(
        n_values,
        values,
        marker="o",
        linestyle=styles[name],
        linewidth=2,
        label=name.capitalize()
                  )

    ax[2].set_title("Convergence Analysis")
    ax[2].set_xlabel("Number of partitions")
    ax[2].set_ylabel("Absolute error")
    ax[2].legend()

    for axis in ax:
        axis.grid(alpha=0.2)

    fig.suptitle(
        "Numerical Integration and Error Analysis",
        fontsize=16
    )

    print(f"Method             : {method}")
    print(f"Partitions         : {n}")
    print(f"Approximation      : {approximation:.10f}")
    print(f"SciPy integral     : {reference:.10f}")
    print(f"Absolute error     : {absolute_error:.10f}")
    print(f"Quad error estimate: {quad_error:.3e}")

    plt.show()


def main():
    visualize(
        func=f,
        derivative=df,
        a=0,
        b=np.pi,
        n=20,
        method="midpoint"
    )


if __name__ == "__main__":
    main()