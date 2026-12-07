# import numpy as np
# import matplotlib.pyplot as plt
# from sklearn.decomposition import PCA
# from sklearn.preprocessing import StandardScaler
# import seaborn as sns
# import pandas as pd
# # Generate synthetic data
# data = sns.load_dataset("penguins").dropna()
# fl_n_bm = np.column_stack((data["flipper_length_mm"],data["body_mass_g"]))

# # def sample(x):
# #  boot_sample = np.random.choice(len(x),size=len(x),replace=False)
# #  sampled = x[boot_sample]
# #  return sampled

# print(data["flipper_length_mm"].dtype)


# cov = np.cov(fl_n_bm,rowvar=False)
#  # covariance matrix

# # print(a11)
# # print(a12)
# # print(a21)
# # print(a22)

# mean = np.mean(fl_n_bm, axis=0)

# data = np.random.multivariate_normal(mean, cov, 500)
# df = pd.DataFrame(data, columns=['Feature 1', 'Feature 2'])
# # Standardize the data
# scaler = StandardScaler()
# scaled_data = scaler.fit_transform(df)
# # Apply PCA
# pca = PCA(n_components=2)
# pca_result = pca.fit_transform(scaled_data)
# df_pca = pd.DataFrame(pca_result, columns=['PC1', 'PC2'])

# # Explained variance
# explained_variance = pca.explained_variance_ratio_
# print(f'Explained variance by PC1: {explained_variance[0]:.2f}')
# print(f'Explained variance by PC2: {explained_variance[1]:.2f}')

# eigenvectors = pca.components_
# # print("Eigenvectors:")
# # print(eigenvectors)

# # Visualization
# plt.figure(figsize=(8, 6))
# sns.scatterplot(x='PC1', y='PC2', data=df_pca, alpha=0.7)

# cols =["red", "green"]

# for i, (vec, val,c) in enumerate(zip(eigenvectors, explained_variance,cols)):
  
#    plt.quiver(
#     0, #x1
#     0, #y1
#     vec[0]*np.sqrt(val)*3, #x2
#     vec[1]*np.sqrt(val)*3,#y2
#     color =c
#    )                    # Scale arrows by sqrt(eigenvalue) for visibility

#    plt.plot(
#     [0,0],      #[x1,y1]
#     [vec[0]*np.sqrt(val)*3,vec[1]*np.sqrt(val)*3], #[x2,y2]
#     color=c,
#     linestyle= "--",
#     lw=1
#    )

#    plt.text(
#         vec[0] * np.sqrt(val)*2.1, #x
#         vec[1] * np.sqrt(val)*2.1, #y
#         f"PC{i+1}",
#         color=c,
#         fontsize=12
#     )
   
   
# #PC AXES USING ANNOTATE

# # for i, (vec, val,c) in enumerate(zip(eigenvectors, explained_variance,cols)):
# #  plt.annotate('', xy=(vec[0]*np.sqrt(val)
# #                          , vec[1]*np.sqrt(val)), 
# #              xytext=(0,0),
# #              arrowprops=dict(facecolor= c, edgecolor=c, width=2, headwidth=8),
# #              fontsize=12, color=c)  


# #PC AXES USING MATPLOTLIB ARROW + TEXT

# # for i, (vec, val,c) in enumerate(zip(eigenvectors, explained_variance,cols)):
# #     plt.arrow(
# #         0, 0,                      # start at origin
# #         vec[0] * np.sqrt(val) * 3, # x direction
# #         vec[1] * np.sqrt(val) * 3, # y direction
# #         color=c,
# #         width=0.01,
# #         head_width=0.15,
# #         length_includes_head=True
# #     )
# #     plt.text(
# #         vec[0] * np.sqrt(val) * 3,
# #         vec[1] * np.sqrt(val) * 3,
# #         f"PC{i+1}",
# #         color=c,
# #         fontsize=12
# #     )

# #PLOTTING X AND Y AXES
# plt.axhline(0, color="gray", linewidth=0.5)
# plt.axvline(0, color="gray", linewidth=0.5)

# #FIGURE ASPECTS
# plt.xlabel('Principal Component 1')
# plt.ylabel('Principal Component 2')
# plt.title('PCA of Synthetic Data')
# plt.gca().set_aspect("equal", adjustable="box")
# plt.grid(True)
# plt.show()
 

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


def load_data(synthetic=True, n_samples=500, seed=42):
    """Load penguin features or generate synthetic Gaussian data."""

    penguins = sns.load_dataset("penguins")

    features = [
        "flipper_length_mm",
        "body_mass_g"
    ]

    data = penguins[features].dropna().to_numpy(
        dtype=float
    )

    if synthetic:
        rng = np.random.default_rng(seed)

        mean = np.mean(data, axis=0)

        cov = np.cov(data, rowvar=False)

        data = rng.multivariate_normal(
            mean,
            cov,
            size=n_samples
        )

    return data


def manual_pca(data):
    """Implement PCA using covariance eigendecomposition."""

    data = np.asarray(data, dtype=float)

    # Standardization
    mean = np.mean(data, axis=0)

    std = np.std(data, axis=0, ddof=0)

    if np.any(std == 0):
        raise ValueError(
            "Constant features cannot be standardized."
        )

    X = (data - mean) / std

    # Sample covariance matrix
    n_samples = X.shape[0]

    cov = (X.T @ X) / (n_samples - 1)

    # Eigendecomposition
    eigenvalues, eigenvectors = np.linalg.eigh(cov)

    # Sort eigenvalues in descending order
    order = np.argsort(eigenvalues)[::-1]

    eigenvalues = eigenvalues[order]

    eigenvectors = eigenvectors[:, order]

    # Transform data into principal component space
    Z = X @ eigenvectors

    # Explained variance ratios
    explained_variance_ratio = (
        eigenvalues / np.sum(eigenvalues)
    )

    return (
        X,
        cov,
        eigenvalues,
        eigenvectors,
        Z,
        explained_variance_ratio,
        mean,
        std
    )


def reconstruct_data(Z, eigenvectors, n_components):
    """Reconstruct standardized data from retained components."""

    if not 1 <= n_components <= eigenvectors.shape[1]:
        raise ValueError("Invalid number of components")

    Z_reduced = Z[:, :n_components]

    V_reduced = eigenvectors[:, :n_components]

    X_reconstructed = Z_reduced @ V_reduced.T

    return X_reconstructed


def reconstruction_error(X, X_reconstructed):
    """Calculate reconstruction error metrics."""

    residuals = X - X_reconstructed

    squared_distances = np.sum(
        residuals**2,
        axis=1
    )

    mse = np.mean(residuals**2)

    rmse = np.sqrt(mse)

    total_squared_error = np.sum(squared_distances)

    return mse, rmse, total_squared_error


def validate_pca(
    data,
    X,
    eigenvalues,
    eigenvectors,
    Z,
    explained_variance_ratio,
    X_reconstructed
):
    """Validate the manual implementation against scikit-learn."""

    scaler = StandardScaler()

    X_sklearn = scaler.fit_transform(data)

    pca = PCA(
        n_components=2,
        svd_solver="full"
    )

    Z_sklearn = pca.fit_transform(X_sklearn)

    # Eigenvector signs are arbitrary.
    reference_vectors = pca.components_.T

    signs = np.where(
        np.sum(
            eigenvectors * reference_vectors,
            axis=0
        ) < 0,
        -1,
        1
    )

    np.testing.assert_allclose(
        X,
        X_sklearn,
        atol=1e-10
    )

    np.testing.assert_allclose(
        eigenvalues,
        pca.explained_variance_,
        atol=1e-10
    )

    np.testing.assert_allclose(
        explained_variance_ratio,
        pca.explained_variance_ratio_,
        atol=1e-10
    )

    # Individual eigenvectors are only uniquely defined
    # up to sign when their eigenvalues are distinct.
    if not np.isclose(
        eigenvalues[0],
        eigenvalues[1]
    ):
        np.testing.assert_allclose(
            eigenvectors * signs,
            reference_vectors,
            atol=1e-10
        )

        np.testing.assert_allclose(
            Z * signs,
            Z_sklearn,
            atol=1e-10
        )

    # Verify that PCA decorrelates the data.
    np.testing.assert_allclose(
        np.cov(Z, rowvar=False),
        np.diag(eigenvalues),
        atol=1e-10
    )

    # Verify lossless reconstruction with all components.
    np.testing.assert_allclose(
        Z @ eigenvectors.T,
        X,
        atol=1e-10
    )

    # Verify reconstruction error equals discarded variance,
    # when normalized by n - 1.
    discarded_variance = (
        np.sum((X - X_reconstructed)**2)
        / (len(X) - 1)
    )

    np.testing.assert_allclose(
        discarded_variance,
        eigenvalues[1],
        atol=1e-10
    )

    print("\nAll PCA validation checks passed.")


def visualize(
    X,
    Z,
    eigenvalues,
    eigenvectors,
    explained_variance_ratio,
    X_reconstructed
):
    """Visualize PCA geometry and reconstruction."""

    fig, axes = plt.subplots(
        2, 2,
        figsize=(13, 10),
        layout="constrained"
    )

    ax1, ax2, ax3, ax4 = axes.ravel()

    colors = ["tab:red", "tab:green"]

    # Three standard deviations along each eigenvector.
    arrows = (
        eigenvectors
        * (3 * np.sqrt(eigenvalues))
    )

  
    # PLOT 1: Original standardized feature space
  

    ax1.scatter(
        X[:, 0],
        X[:, 1],
        s=14,
        alpha=0.35
    )

    for i, arrow in enumerate(arrows.T):

        ax1.quiver(
            0,
            0,
            arrow[0],
            arrow[1],
            angles="xy",
            scale_units="xy",
            scale=1,
            color=colors[i],
            width=0.008,
            zorder=5,
            label=f"PC{i + 1}"
        )

        ax1.plot(
            [-arrow[0], arrow[0]],
            [-arrow[1], arrow[1]],
            linestyle="--",
            color=colors[i],
            alpha=0.6
        )

    ax1.set_title("Standardized Feature Space")

    ax1.set_xlabel("Flipper length (standardized)")

    ax1.set_ylabel("Body mass (standardized)")

    ax1.legend()

  
    # PLOT 2: Principal component space
  

    ax2.scatter(
        Z[:, 0],
        Z[:, 1],
        s=14,
        alpha=0.35
    )

    ax2.set_title("Principal Component Space")

    ax2.set_xlabel("PC1 score")

    ax2.set_ylabel("PC2 score")

  
    # PLOT 3: Dimensionality reduction
  

    ax3.scatter(
        X[:, 0],
        X[:, 1],
        s=14,
        alpha=0.18,
        label="Original data"
    )

    ax3.scatter(
        X_reconstructed[:, 0],
        X_reconstructed[:, 1],
        s=12,
        alpha=0.65,
        color="tab:red",
        label="PC1 reconstruction"
    )

    # Display residuals for a subset of observations.
    indices = np.linspace(
        0,
        len(X) - 1,
        min(40, len(X)),
        dtype=int
    )

    for i in indices:

        ax3.plot(
            [
                X[i, 0],
                X_reconstructed[i, 0]
            ],
            [
                X[i, 1],
                X_reconstructed[i, 1]
            ],
            color="gray",
            alpha=0.35,
            linewidth=0.8
        )

    ax3.set_title("Projection onto PC1")

    ax3.set_xlabel("Flipper length (standardized)")

    ax3.set_ylabel("Body mass (standardized)")

    ax3.legend()

  
    # PLOT 4: Explained variance ratio
  

    bars = ax4.bar(
        ["PC1", "PC2"],
        explained_variance_ratio * 100,
        color=colors,
        alpha=0.8
    )

    ax4.bar_label(
        bars,
        fmt="%.2f%%",
        padding=3
    )

    ax4.set_title("Explained Variance Ratio")

    ax4.set_ylabel("Percentage of total variance")

    ax4.set_ylim(0, 110)

  
    # Common plot settings
  

    for ax in [ax1, ax2, ax3]:

        ax.axhline(
            0,
            color="gray",
            linewidth=0.6
        )

        ax.axvline(
            0,
            color="gray",
            linewidth=0.6
        )

        ax.set_aspect(
            "equal",
            adjustable="box"
        )

        ax.grid(alpha=0.2)

    # Identical limits for original and reconstructed
    # feature spaces.
    limit = 1.1 * max(
        np.max(np.abs(X)),
        np.max(np.abs(X_reconstructed)),
        np.max(np.abs(arrows))
    )

    for ax in [ax1, ax3]:

        ax.set_xlim(-limit, limit)

        ax.set_ylim(-limit, limit)

    fig.suptitle(
        "Principal Component Analysis\n"
        "Covariance, Projection and Reconstruction",
        fontsize=17,
        fontweight="bold"
    )

    plt.show()


def main():

    data = load_data(
        synthetic=True,
        n_samples=500,
        seed=42
    )

    (
        X,
        cov,
        eigenvalues,
        eigenvectors,
        Z,
        explained_variance_ratio,
        mean,
        std

    ) = manual_pca(data)

    X_reconstructed = reconstruct_data(
        Z,
        eigenvectors,
        n_components=1
    )

    mse, rmse, total_error = reconstruction_error(
        X,
        X_reconstructed
    )

    # Reconstruct observations in original units.
    original_units = (
        X_reconstructed * std + mean
    )

    print("\nOriginal covariance matrix:")
    print(np.cov(data, rowvar=False))

    print("\nStandardized covariance matrix:")
    print(cov)

    print("\nEigenvalues:")
    print(eigenvalues)

    print("\nEigenvectors (columns):")
    print(eigenvectors)

    print("\nExplained variance ratios:")
    print(explained_variance_ratio)

    print("\nCovariance in PC space:")
    print(np.cov(Z, rowvar=False))

    print("\nOrthogonality check:")
    print(eigenvectors.T @ eigenvectors)

    print("\nOriginal data shape:", X.shape)

    print("Reduced data shape:", Z[:, :1].shape)

    print("Reconstructed shape:", X_reconstructed.shape)

    print("\nReconstruction error:")

    print(f"MSE: {mse:.6f}")

    print(f"RMSE: {rmse:.6f}")

    print(f"Total squared error: {total_error:.6f}")

    print("\nFirst five reconstructed observations")
    print("in original measurement units:")

    print(original_units[:5])

    validate_pca(
        data,
        X,
        eigenvalues,
        eigenvectors,
        Z,
        explained_variance_ratio,
        X_reconstructed
    )

    visualize(
        X,
        Z,
        eigenvalues,
        eigenvectors,
        explained_variance_ratio,
        X_reconstructed
    )


if __name__ == "__main__":
    main() 
    
    



