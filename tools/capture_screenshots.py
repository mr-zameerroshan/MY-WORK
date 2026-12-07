import argparse
import runpy
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "screenshots"

PROJECTS = [
    "probability_statistics/multivariate_gaussian.py",
    "machine_learning/pca_visualizer.py",
    "machine_learning/clustermap_visualizer.py",
    "calculus/gradient_descent_2d.py",
    "linear_algebra/matrix_transformation.py",
    "machine_learning/decision_boundary.py",
    "probability_statistics/monte_carlo_integration.py",
    "probability_statistics/clt_visualizer.py",
    "information_theory/kl_divergence.py",
    "probability_statistics/bootstrap_ci.py",
]


def capture(project, overwrite=False):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    path = ROOT / project
    OUTPUT.mkdir(parents=True, exist_ok=True)
    plt.show = lambda *args, **kwargs: None

    namespace = runpy.run_path(str(path), run_name="__main__")

    # Advance the two animations using their existing callbacks.
    if path.stem == "clustermap_visualizer":
        model = namespace["model"]
        model.fig.canvas.draw()
        frame = int(0.85 * (len(model.clusterss) - 1))
        model.plotting(frame)

    elif path.stem == "decision_boundary":
        plotter = namespace["plotter"]
        plotter.fig.canvas.draw()
        for frame in range(len(plotter.indices)):
            plotter.Plot(frame)

    figures = plt.get_fignums()
    if not figures:
        raise RuntimeError("No Matplotlib figures found")

    for i, number in enumerate(figures, start=1):
        fig = plt.figure(number)
        suffix = "" if i == 1 else f"_{i}"
        destination = OUTPUT / f"{path.stem}{suffix}.png"
        if destination.exists() and not overwrite:
            print(f"[SKIP] {destination.name}: already exists", flush=True)
        else:
            fig.savefig(destination, dpi=160)
            print(f"[SAVED] {destination.name}", flush=True)

    plt.close("all")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--capture", help=argparse.SUPPRESS)
    args = parser.parse_args()

    if args.capture:
        capture(args.capture, args.overwrite)
        return

    failed = []
    for project in PROJECTS:
        command = [sys.executable, str(Path(__file__).resolve()),
                   "--capture", project]
        if args.overwrite:
            command.append("--overwrite")

        try:
            result = subprocess.run(command, cwd=ROOT, timeout=180)
            if result.returncode != 0:
                failed.append(project)
        except subprocess.TimeoutExpired:
            print(f"[TIMEOUT] {project}", flush=True)
            failed.append(project)

    print(f"\nSuccessful projects: {len(PROJECTS) - len(failed)}/{len(PROJECTS)}")
    print(f"Failed or timed out: {len(failed)}")
    for project in failed:
        print(f"  {project}")
    print(f"Output: {OUTPUT}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
