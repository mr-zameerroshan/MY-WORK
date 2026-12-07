import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as sm

data  =  sns.load_dataset("titanic")
data_cleaned = data[data["fare"].notna() & data["survived"].notna()]


#CREATING NON-PARAMETRIC SYNTHETIC DATA

fig,ax = plt.subplots()

fr = data_cleaned["fare"]

al = data_cleaned["survived"]

fr_n_al = np.column_stack((fr,al))

boot_sample_indices = np.random.choice(len(fr_n_al),size=len(fr_n_al),replace=True)
boot_sample = fr_n_al[boot_sample_indices]

al_ab = boot_sample[:,1]

fr_ab = boot_sample[:,0]

boot_sample =  pd.DataFrame({"fr_ab":fr_ab,
                              "al_ab":al_ab})



#sigmoid function
x_sm = sm.add_constant(fr_ab)
model = sm.Logit(al_ab,x_sm).fit(disp=False)

#x values of the curve

x_val_cont = np.linspace(fr_ab.min(),fr_ab.max(),400)

x_val = sm.add_constant(x_val_cont)

#final sigmoid

y_sig_cu = model.predict(x_val)

b0,b1 = model.params

from scipy.special import expit
#tangent or derivatives to the curve
def curve(x):
  return  expit(b0 + b1*x)  #1/(1+(np.exp(-(b0 +b1*x))))

h = 1e-6
def derivative_o_slope(x):
  return (curve(x+h) - curve(x-h))/(2*h)

xp = np.random.choice(x_val_cont)#[:,1],size=1,replace=True)
yp = curve(xp)

m = derivative_o_slope(xp) 

def y_coor_tang(x):
  return m*(x-xp) + yp

#finally plotting

# sf = sns.regplot(data=boot_sample,y= "al_ab" ,x = "fr_ab",logistic=True,ci=None)
# tangent = sns.lineplot(x= x_val[:,1],y=y_coor_tang(x_val[:,1]))

sns.scatterplot(
    data=boot_sample,
    y="al_ab",
    x="fr_ab",
    ax=ax
)

sns.lineplot(
    x=x_val[:, 1],
    y=y_coor_tang(x_val[:, 1]),
    ax=ax
)

ax.plot(x_val_cont, y_sig_cu)

plt.show()