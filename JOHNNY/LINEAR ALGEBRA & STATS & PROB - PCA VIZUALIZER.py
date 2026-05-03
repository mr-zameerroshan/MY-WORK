import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import seaborn as sns
import pandas as pd
# Generate synthetic data
data = sns.load_dataset("penguins").dropna()
fl_n_bm = np.column_stack((data["flipper_length_mm"],data["body_mass_g"]))

# def sample(x):
#  boot_sample = np.random.choice(len(x),size=len(x),replace=False)
#  sampled = x[boot_sample]
#  return sampled
print(data["flipper_length_mm"].dtype)


cov = np.cov(fl_n_bm,rowvar=False)
 # covariance matrix

# print(a11)
# print(a12)
# print(a21)
# print(a22)

mean = np.mean(fl_n_bm, axis=0)

data = np.random.multivariate_normal(mean, cov, 500)
df = pd.DataFrame(data, columns=['Feature 1', 'Feature 2'])
# Standardize the data
scaler = StandardScaler()
scaled_data = scaler.fit_transform(df)
# Apply PCA
pca = PCA(n_components=2)
pca_result = pca.fit_transform(scaled_data)
df_pca = pd.DataFrame(pca_result, columns=['PC1', 'PC2'])

# Explained variance
explained_variance = pca.explained_variance_ratio_
print(f'Explained variance by PC1: {explained_variance[0]:.2f}')
print(f'Explained variance by PC2: {explained_variance[1]:.2f}')

eigenvectors = pca.components_
# print("Eigenvectors:")
# print(eigenvectors)

# Visualization
plt.figure(figsize=(8, 6))
sns.scatterplot(x='PC1', y='PC2', data=df_pca, alpha=0.7)

cols =["red", "green"]

for i, (vec, val,c) in enumerate(zip(eigenvectors, explained_variance,cols)):
  
   plt.quiver(
    0, #x1
    0, #y1
    vec[0]*np.sqrt(val)*3, #x2
    vec[1]*np.sqrt(val)*3,#y2
    color =c
   )                    # Scale arrows by sqrt(eigenvalue) for visibility

   plt.plot(
    [0,0],      #[x1,y1]
    [vec[0]*np.sqrt(val)*3,vec[1]*np.sqrt(val)*3], #[x2,y2]
    color=c,
    linestyle= "--",
    lw=1
   )

   plt.text(
        vec[0] * np.sqrt(val)*2.1, #x
        vec[1] * np.sqrt(val)*2.1, #y
        f"PC{i+1}",
        color=c,
        fontsize=12
    )
   
   
#PC AXES USING ANNOTATE

# for i, (vec, val,c) in enumerate(zip(eigenvectors, explained_variance,cols)):
#  plt.annotate('', xy=(vec[0]*np.sqrt(val)
#                          , vec[1]*np.sqrt(val)), 
#              xytext=(0,0),
#              arrowprops=dict(facecolor= c, edgecolor=c, width=2, headwidth=8),
#              fontsize=12, color=c)  


#PC AXES USING MATPLOTLIB ARROW + TEXT

# for i, (vec, val,c) in enumerate(zip(eigenvectors, explained_variance,cols)):
#     plt.arrow(
#         0, 0,                      # start at origin
#         vec[0] * np.sqrt(val) * 3, # x direction
#         vec[1] * np.sqrt(val) * 3, # y direction
#         color=c,
#         width=0.01,
#         head_width=0.15,
#         length_includes_head=True
#     )
#     plt.text(
#         vec[0] * np.sqrt(val) * 3,
#         vec[1] * np.sqrt(val) * 3,
#         f"PC{i+1}",
#         color=c,
#         fontsize=12
#     )

#PLOTTING X AND Y AXES
plt.axhline(0, color="gray", linewidth=0.5)
plt.axvline(0, color="gray", linewidth=0.5)

#FIGURE ASPECTS
plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.title('PCA of Synthetic Data')
plt.gca().set_aspect("equal", adjustable="box")
plt.grid(True)
plt.show()
 
    
    
    



