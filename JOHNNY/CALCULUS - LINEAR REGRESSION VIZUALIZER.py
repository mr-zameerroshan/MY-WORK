import numpy as np
import pandas as pd
import seaborn as sns
import seaborn.objects as so
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# fig = plt.figure(figsize=(10,6))
# ax = fig.add_axes([0.35, 0.1, 0.50, 0.8])

penguins = sns.load_dataset("penguins")

penguins_clean = penguins[penguins["flipper_length_mm"].notna() & penguins["body_mass_g"].notna()]

flipper_l = penguins_clean[["flipper_length_mm"]]

body_ms = penguins_clean["body_mass_g"]

# lm = sns.lmplot(data=penguins_clean,x="flipper_length_mm",y="body_mass_g",robust=True)

model = LinearRegression().fit(flipper_l,body_ms)

penguins_clean["y_pred"] = model.predict(flipper_l)


p1 = (
      so.Plot(data=penguins_clean,x="flipper_length_mm",y=body_ms)
      .add(so.Dot(pointsize=4,color="xkcd:red",stroke=12,edgecolor="black"))
      .add(so.Line(color="xkcd:gray"),y="y_pred")
      .add(so.Range(color="xkcd:gold"),ymin = body_ms,ymax = "y_pred")

     )
           #stroke = edgewidth
p1.show()





































