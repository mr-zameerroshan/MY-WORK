#current projects

* Python
* matplotlib
* seaborn
* OOP
* **Linear Algebra**
* **Calculus**
* **Statistics**
* **Probability**


# **WEEK 1 — Linear Algebra + Python + Visualization + OOP**

## **Day 1 – Vector Operations Visualizer (Linear Algebra)**

Build a class:

* `Vector2D` with methods add, subtract, dot, magnitude
* Plot two vectors on a 2D plane using matplotlib
* Show resultant vectors
* Annotate angles

**Math used:** vector addition, dot product, geometry
**Skill:** OOP + basic visualization

---

## **Day 2 – Matrix Transformation Visualizer (Linear Algebra)**

Write a class:

* `MatrixTransform` that applies 2×2 transformations to 2D points
* Visualize transformations (rotation, scaling, shear)
* Plot before/after on same axes

**Math:** matrices, transformations
**Skill:** custom matplotlib animations

---

## **Day 3 – Eigenvectors & Eigenvalues Plot**

Build:

* `EigenVisualizer` class
* Compute eigenvectors of a 2×2 matrix
* Plot matrix grid before & after applying transformation
* Plot eigenvectors as arrows

**Math:** eigen decomposition
**Skill:** advanced matplotlib quivers

---

## **Day 4 – Gradient Descent Curve Plot (Calculus)**

Class:


* `GradientDescent1D`
* Implement gradient descent on a simple function f(x)=x²+2x+1
* Plot:

  * function curve
  * tangent lines
  * steps of descent

**Math:** derivatives
**Skill:** using matplotlib annotations

---

## **Day 5 – Numerical vs Analytical Derivatives**

Class:

* `DerivativeComparator`
* Compute:

  * analytical derivative
  * numerical derivative (finite diff)
  * Plot both curves on same graph

**Math:** calculus (derivative rules)
**Skill:** comparing curves

---

## **Day 6 – Area Under Curve using Integration**

Class:

* `IntegrationVisualizer`
* Show area under f(x)=sin(x) from 0 to π
* Use Riemann sums (visual rectangles)
* Compare numeric integral vs scipy result

**Math:** definite integrals
**Skill:** shaded region plots

---

## **Day 7 – Bivariate Function Surface**

Class:

* `SurfacePlot3D`
* Plot z = x² − y²
* Add contour lines
* Add gradient directions

**Math:** multivariable calculus
**Skill:** 3D plots + seaborn contours

---

# **WEEK 2 — Statistics + Probability + ML-style Visualisations + OOP**

## **Day 8 – Probability Distribution Simulator**

Class:

* `DistributionSimulator`
* Simulate:

  * Normal
  * Exponential
  * Uniform
* Plot histogram + PDF using seaborn
* Compare empirical mean/var with theoretical values

**Math:** probability distributions
**Skill:** seaborn distplot replacement (histplot + kde)

---

## **Day 9 – Central Limit Theorem Visualization**

Class:

* `CLTVisualizer`
* Draw samples from any distribution
* Show:

  * sample distribution
  * distribution of sample means
* Plot how it approaches normal

**Math:** CLT
**Skill:** grids + seaborn kde

---

## **Day 10 – Law of Large Numbers Simulator**

Class:

* `LLNVisualizer`
* Repeated sampling from distribution
* Plot how sample mean converges to true mean
* Line plot with running mean

**Math:** probability + expectation
**Skill:** time-series plots

---

## **Day 11 – Correlation & Covariance Heatmap**

Class:

* `CorrelationAnalyzer`
* Generate synthetic data
* Compute:

  * covariance matrix
  * correlation matrix
* Plot seaborn heatmap with mask

**Math:** covariance, correlation 
**Skill:** pandas + seaborn heatmap

---

## **Day 12 – Regression Line using Least Squares**

Class:

* `LinearRegressionVisualizer`
* Solve regression using linear algebra (normal equation)
* Plot:

  * data scatter
  * fitted line
  * residuals

**Math:** least squares, matrix algebra
**Skill:** advanced scatter styling

---

## **Day 13 – Logistic Curve + Sigmoid Explanation**

Class:

* `SigmoidVisualizer`
* Plot sigmoid function
* Show derivatives
* Plot logistic regression boundary on synthetic data

**Math:** logistic function, derivatives
**Skill:** curve plotting + classification boundary

---

## **Day 14 – Hypothesis Testing Visualizer**

Class:

* `HypothesisTester`
* Compare two distributions
* Show:

  * sampling distributions
  * confidence intervals
  * p-value region shaded
* Use seaborn distribution plots

**Math:** statistical inference
**Skill:** shading + annotations

---




* Python
* OOP
* matplotlib + seaborn
* **Linear Algebra**
* **Calculus**
* **Probability**
* **Statistics**
* **ML-style math intuition**



---

# **WEEK 3 — High-Level ML Math + Visualization (Day 15–21)**

## **Day 15 — PCA Visualizer (Linear Algebra + Statistics)**

Build a class `PCAVisualizer` that:

* Computes PCA from scratch using SVD
* Projects 2D/3D data into principal components
* Plots:

  * eigenvectors
  * projected points
  * explained variance barplot

**Concepts:** covariance matrix, eigenvectors, dimensionality reduction.

---

## **Day 16 — Multivariate Gaussian Contours (Probability + Linear Algebra)**

Class: `Gaussian2DPlotter`

* Generate samples from a multivariate        Gaussian                                                               
* Plot confidence ellipses (1σ, 2σ, 3σ)
* Visualize covariance structure
* Show effect of covariance change                                                                                                                                           

**Concepts:** Σ matrix, correlations, pdf surfaces.

---

## **Day 17 — Gradient Descent in 2D (Calculus + Visualization)**

Class: `GradientDescent2D`

* Define f(x, y) = x² + y² + 3xy
* Compute gradient vector field
* Plot:

  * surface
  * contour map
  * descent path with arrows

**Concepts:** partial derivatives, vector fields, optimization.

---

## **Day 18 — Monte-Carlo Integration Visualizer (Probability + Calculus)**

Class: `MonteCarloIntegrator`

* Estimate area under curve or region
* Plot:

* accepted/rejected points
* Compare Monte-Carlo result with analytical integral

**Concepts:** random sampling, estimator variance.

---

## **Day 19 — KL Divergence Visualizer (Information Theory + Probability)**

Class: `KLDivergencePlotter`

* Define two distributions(e.g., Gaussian)
* Plot both PDFs
* Shade KL divergence region
* Compute KL(P||Q) numerically

**Concepts:** divergence, pdf comparison, entropy intuition.

---

## **Day 20 — Bayesian Updating Visualizer (Probability)**

Class: `BayesUpdater`

* Prior: Beta(α, β)
* Likelihood: Bernoulli data
* Update posterior after each observation
* Plot prior → posterior evolution

**Concepts:** Bayes rule, conjugate priors, posterior inference.

---

## **Day 21 — Correlation vs Causation Simulation (Statistics)**

Class: `CausalSimulator`

* Generate synthetic datasets
* Show:

  * strong correlation without causal mechanism
  * confounding
  
* Plot scatter + regression

**Concepts:** correlation structure, confounders.

---

# **WEEK 4 — Advanced Modeling Math + OOP Mini-Framework (Day 22–30)**

## **Day 22 — Loss Function Visualizer (ML + Calculus)**

Class: `LossFunctionPlotter`

* Plot:

  * MSE
  * MAE
  * Huber
* Show gradient for each at sample point

**Concepts:** loss curvature, derivative discontinuity.

---

## **Day 23 — Decision Boundary Visualizer (Linear Algebra + Probability)**

Class: `DecisionBoundaryPlotter`

* Generate 2-class synthetic data
* Fit a linear classifier using analytic solution
* Plot boundary line
* Show margin regions

**Concepts:** linear separability, dot products.

---

## **Day 24 — Softmax + Cross-Entropy Visualizer (Probability + Calculus)**

Class: `SoftmaxVisualizer`

* Plot softmax values across a vector
* Animate temperature parameter
* Plot cross-entropy surface for two-class outputs

**Concepts:** exponentiation, normalization, gradient behavior.

---

## **Day 25 — Sampling Methods Demonstrator (Probability)**

Class: `SamplingVisualizer`

* Compare:

  * random sampling
  * stratified sampling
  * importance sampling
* Plot sampling distributions vs population

**Concepts:** estimator variance, bias.

---

## **Day 26 — Autograd-like Mini Engine (Calculus + OOP)**

Class: `Scalar` object that:

* Stores value + gradient
* Supports operations:

  * +, ×, power
* Builds computation graph
* Perform backward pass manually
* Compare gradients to numerical estimation

**Concepts:** computational graphs, reverse-mode differentiation.

---

## **Day 27 — Heatmap + Clustering (Statistics + Linear Algebra)**

Class: `ClusterVisualizer`

* Compute distance matrix
* Run simple hierarchical clustering
* Plot clustered heatmap using seaborn clustermap

**Concepts:** distance metrics, linkage.

---

## **Day 28 — Confidence Intervals & Bootstrap (Statistics)**

Class: `BootstrapCIVisualizer`

* Generate bootstrapped samples
* Plot:

  * distribution of sample means
  * 95% confidence interval
* Compare with analytical CI

**Concepts:** sampling distribution, estimation.

---

## **Day 29 — Entropy & Information Gain Visualizer (Information Theory)**


Class: `EntropyPlotter`

* Plot entropy vs class probability
* Visualize information gain in a toy dataset (decision tree split)


**Concepts:** uncertainty measurement, splitting criteria.

---

## **Day 30 — Build Your Own Visualization Framework (OOP)**

Final mini-project:
Create a folder/package:

CODE:
```
myviz/
    base.py         # BasePlot class
    algebra.py      # linear algebra visualizers
    calculus.py     # derivatives, gradient descent
    stats.py        # distributions, CLT, CI
    ml.py           # PCA, decision boundary, loss
    utils.py        # saving, scaling, color maps
```

* Use inheritance + composition
* Build a unified API like:

CODE:
```
plot = PCAPlot(data).show()
```

**Concepts:** full OOP design for ML visualization.

---



