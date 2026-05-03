import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
#from scipy.stats import norm



def pk(xi):
    pdf_vals = np.array([])
    for i,x in enumerate(xi):
     
     while i != (len(xi) - 1):
      k = (1/np.sqrt(2*np.pi))*np.exp(-np.square(x-xi)/2)
     p_x = np.mean((1/len(x))*(k*(x-xi)))
     pdf_vals = np.append(pdf_vals,p_x)
    return pdf_vals

def wpk(xi):
    pdf_vals = np.array([])
    for i,x in enumerate(xi):
     
     while i != (len(xi) - 1):
      k = (1/np.sqrt(2*np.pi))*np.exp(-np.square(x-xi)/2)

     p = (1/np.sqrt(2*np.pi))*np.exp(-np.square(x)/2)
 
     p_x = np.mean((1/len(x))*(k*(x-xi)))*(p/8)
     pdf_vals = np.append(pdf_vals,p_x)
    return pdf_vals


penguins = sns.load_dataset("penguins").dropna()

#stratified sample

# print(penguins["sex"].unique())

sex_m_fl = penguins.loc[penguins["sex"] == "Male","flipper_length_mm"]

sex_f_fl = penguins.loc[penguins["sex"] == "Female","flipper_length_mm"]

strata = np.append(pk(sex_m_fl),pk(sex_f_fl))

#importance sample

impo = wpk(penguins["flipper_length"])

def plotting(data):
#   mu = np.mean(data)
#   sigma = np.std(data)
  #x = np.linspace(mu - 3*sigma , mu + 3*sigma , 666)
  plt.plot(data)     
#  plt.show()

plotting(strata)
plotting(impo)


plt.show()