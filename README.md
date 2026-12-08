# MY-WORK

**Mathematical foundations of machine learning through Python implementations and interactive visualizations.**

This repository is my ongoing exploration of linear algebra, calculus, probability, statistics and machine learning. I use numerical experiments and visualizations to understand the mathematics behind algorithms as part of my preparation for research in AI/ML and robotics.

The collection includes manual numerical implementations, library-assisted models, real-dataset experiments, interactive controls and animations. It is a learning and experimentation portfolio, not a production ML framework.

## Featured visualizations

### Multivariate Gaussian and PCA

| [Multivariate Gaussian](probability_statistics/multivariate_gaussian.py) | [Principal component analysis](machine_learning/pca_visualizer.py) |
| :---: | :---: |
| ![Gaussian contours](assets/screenshots/multivariate_gaussian.png) | ![PCA output](assets/screenshots/pca_visualizer.png) |
| Covariance, correlation and Gaussian geometry | Standardization, principal axes, dimensionality reduction and reconstruction |

### Classification and clustering

| [Decision boundary](machine_learning/decision_boundary.py) | [Hierarchical clustering](machine_learning/clustermap_visualizer.py) |
| :---: | :---: |
| ![Decision boundary](assets/screenshots/decision_boundary.png) | ![Clustering output](assets/screenshots/clustermap_visualizer.png) |
| Perceptron updates, linear boundaries and functional margins | Distance matrices, single-linkage merges and animated cluster geometry |

### Linear algebra and calculus

| [Matrix transformations](linear_algebra/matrix_transformation.py) | [Multivariable function and gradient field](calculus/gradient_descent_2d.py) |
| :---: | :---: |
| ![Matrix transformations](assets/screenshots/matrix_transformation.png) | ![Gradient field](assets/screenshots/gradient_descent_2d.png) |
| Geometric effects of matrix operations | Quadratic surfaces, contours and derivative-based vector fields |

### Probability and statistical inference

| [Monte Carlo integration](probability_statistics/monte_carlo_integration.py) | [Central limit theorem](probability_statistics/clt_visualizer.py) |
| :---: | :---: |
| ![Monte Carlo integration](assets/screenshots/monte_carlo_integration.png) | ![Central limit theorem](assets/screenshots/clt_visualizer.png) |
| Stochastic numerical integration | Sampling distributions and sample-size effects |

| [KL divergence](information_theory/kl_divergence.py) | [Bootstrap confidence intervals](probability_statistics/bootstrap_ci.py) |
| :---: | :---: |
| ![KL divergence](assets/screenshots/kl_divergence.png) | ![Bootstrap intervals](assets/screenshots/bootstrap_ci.png) |
| Discrete probability comparisons and divergence contributions | Resampling and normal, Student-t and bootstrap intervals |

These are representative program outputs. Some programs use random sampling, so results can vary between runs. Static exports of animations and interactive plots show only selected states.

## Project catalogue

### Linear algebra

| Project | Mathematical focus |
| --- | --- |
| [Vector visualizer](linear_algebra/vector_visualizer.py) | Vector operations and geometry |
| [Matrix transformation](linear_algebra/matrix_transformation.py) | Linear maps and geometric transformations |
| [Eigenvector visualizer](linear_algebra/eigenvector_visualizer.py) | Eigenvalues, eigenvectors and transformations |

### Calculus

| Project | Mathematical focus |
| --- | --- |
| [Derivative comparator](calculus/derivative_comparator.py) | Analytical and numerical derivatives |
| [Gradient descent (1D)](calculus/gradient_descent_1d.py) | Tangents and iterative optimization experiments |
| [Gradient field (2D)](calculus/gradient_descent_2d.py) | Partial derivatives, quadratic surfaces and vector fields |
| [Riemann sums](calculus/riemann_sums.py) | Numerical integration and partitions |
| [3D surface plot](calculus/surface_plot_3d.py) | Multivariable functions and visualization |
| [Autograd visualizer](calculus/autograd_visualizer.py) | Animated descent using an explicit analytical derivative |

### Probability and statistics

| Project | Mathematical focus |
| --- | --- |
| [Distribution simulator](probability_statistics/distribution_simulator.py) | Probability distributions and random sampling |
| [Central limit theorem](probability_statistics/clt_visualizer.py) | Distribution of sample means |
| [Law of large numbers](probability_statistics/lln_visualizer.py) | Running sample averages and convergence |
| [Correlation analyzer](probability_statistics/correlation_analyzer.py) | Correlation and covariance |
| [Hypothesis tester](probability_statistics/hypothesis_tester.py) | Bootstrap comparison of medians and confidence intervals |
| [Monte Carlo integration](probability_statistics/monte_carlo_integration.py) | Randomized integration |
| [Multivariate Gaussian](probability_statistics/multivariate_gaussian.py) | Covariance matrices and Gaussian contours |
| [Correlation vs. causation](probability_statistics/correlation_vs_causation.py) | Statistical association experiments |
| [Sampling simulator](probability_statistics/sampling_simulator.py) | Stratified resampling, kernel density estimation and importance weighting |
| [Bootstrap confidence intervals](probability_statistics/bootstrap_ci.py) | Sampling distributions and interval estimation |

### Machine learning

| Project | Mathematical focus |
| --- | --- |
| [Linear regression](machine_learning/linear_regression.py) | Regression and residual visualization |
| [PCA](machine_learning/pca_visualizer.py) | Standardization, eigenvectors, explained variance and reconstruction |
| [Decision boundary](machine_learning/decision_boundary.py) | Perceptron classification and margins |
| [Sigmoid visualizer](machine_learning/sigmoid_visualizer.py) | Logistic regression and local derivatives |
| [Softmax visualizer](machine_learning/softmax_visualizer.py) | Numerically stable binary softmax applied to linear scores |
| [Loss function visualizer](machine_learning/loss_function_visualizer.py) | Absolute, squared and Huber errors |
| [Clustering visualizer](machine_learning/clustermap_visualizer.py) | Single-linkage hierarchical clustering |

### Information theory

| Project | Mathematical focus |
| --- | --- |
| [KL divergence](information_theory/kl_divergence.py) | Relative entropy between discretized distributions |

## Work in progress

These two projects are intentionally unfinished and excluded from automated runtime verification:

- [Entropy and information gain](work_in_progress/information_gain.py)
- [Bayesian updating](work_in_progress/bayesian_updating.py)

Earlier experimental scripts are retained in [`experiments/`](experiments/). The [original learning roadmap](docs/learning_roadmap.md) records the planned learning progression; its planned features are not a claim that every feature has been implemented.

## Getting started

**Development environment:** Python 3.13.14 on Windows. The seven direct dependencies are pinned in [`requirements.txt`](requirements.txt).

Clone the repository when you have access:

```bash
git clone https://github.com/mr-zameerroshan/MY-WORK.git
cd MY-WORK
```

Create an isolated Python environment on Windows:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run a project:

```powershell
.\.venv\Scripts\python.exe probability_statistics/multivariate_gaussian.py
```

On macOS or Linux with Python 3.13 installed, use `python3.13 -m venv .venv`, then `.venv/bin/python` in place of the Windows interpreter path. A GUI-capable Matplotlib backend is required for interactive windows. Some examples fetch Seaborn datasets on first use and require internet access unless cached.

## Verification and figure export

Local development verification results:

| Check | Result |
| --- | --- |
| Syntax compilation | 27/27 reviewed scripts passed |
| Direct dependency imports | 7/7 passed |
| Installed dependency compatibility | `pip check` passed |
| Non-interactive runtime smoke tests | 27/27 passed |
| Featured figure collection | 10/10 available |

Run the automated smoke tests:

```powershell
.\.venv\Scripts\python.exe tools/verify_projects.py
```

Export the featured figures:

```powershell
.\.venv\Scripts\python.exe tools/capture_screenshots.py
```

The test utility runs projects in separate processes with a non-interactive Matplotlib backend and a timeout. A successful exit does not prove mathematical correctness, GUI callback behavior or full animation correctness. Tests exclude the unfinished and experimental scripts. The recorded results refer to the local development environment, not CI or a clean-environment installation test.

## Scope and limitations

- The hypothesis comparison illustrates bootstrap inference rather than a complete hypothesis-testing framework.
- The softmax example normalizes perceptron scores; it is not a trained softmax regression model or calibrated probability estimator.
- The multivariable quadratic example visualizes a surface and vector field, not a complete iterative optimization algorithm. The autograd-named script uses an explicit derivative rather than a reverse-mode differentiation engine.
- The KL divergence example uses sample-dependent discretization; comparisons across different partitions require care.
- The sampling example compares stratified resampling with an importance-weighted, smoothed Gaussian target restricted to the proposal range.

## Tools and libraries

Python, NumPy, Pandas, Matplotlib, Seaborn, SciPy, scikit-learn and Statsmodels.

## Author

**Roshan** · [GitHub](https://github.com/mr-zameerroshan)

B.Tech Computer Science and Engineering student developing mathematical and computational foundations for research in AI/ML-integrated robotics.

---
### NOTICE

## Continued Development

MY-WORK represents my initial exploration of the mathematical and computational foundations of machine learning.

Further development continues through two specialized repositories:

| Repository | Focus |
|---|---|
| [ONMYOWN](https://github.com/mr-zameerroshan/ONMYOWN) | Independent mathematical implementations, derivations and visualizations |
| [VIZplus](https://github.com/mr-zameerroshan/VIZplus) | Scientific computing, statistical experimentation and machine learning |

These repositories extend the foundations established in MY-WORK through deeper mathematical exploration and computational experimentation.

---