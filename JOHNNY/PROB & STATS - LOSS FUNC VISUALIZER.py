import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

diamonds = sns.load_dataset("diamonds").dropna()

#print(diamonds.dtypes)

sum = 0
def mae(xa,xp):
    for a,p in zip(xa,xp):
     sum += np.abs(a-p)
    return sum / len(xa)

def mse(xa,xp):
    for a,p in zip(xa,xp):
     sum += (a-p)**2
    return sum / len(xa)


def huber(xa,xp):
   d = np.percentile(xa,75)
   de = 1.345*d

   if xp <= de:
      hu = 0.5*((xa - xp)**2)
   else:
      hu = de*(np.abs(xa-xp)-(0.5*de))

def plot(xa,xp,func,cr):
   plt.plot(xp,func(xa,xp),color=cr,label= func)

def pb_n_mdp(col,n):
 coli = diamonds[col]
 sample = np.random.choice(coli,size=n,replace=True)
 def p():
  try:
   pb_list = []
#     list_e = []
#     for val in sample:
#         count = 0
#         if val not in list_e:
#             count += 1
#             list_e.append({val:count})
#         else:
#             for dicti in list_e:
#                 dicti["val"] += 1
#     for dicti in list_e:
#         prob = dicti["x"] / len(sample)             
#         return prob
   dict_e_valncount = dict()
   uniq_vals,counts = np.unique(
                                      sample,
                                      return_index=False,
                                      return_counts=True

                                            )
   for uv,cou in zip(uniq_vals,counts):
    dict_e_valncount[uv] = cou
   
   for key in dict_e_valncount.keys():
    count = dict_e_valncount[key]
    prob = count/len(sample)
    pb_list.append(prob)

   return pb_list
  
  except ValueError:
   print("please enter valid sampleumn name and element")

 def q():
   q_list = []
   var = np.var(sample)
   for x in sample:
    re = (1/np.sqrt(2*3.14*var))*np.exp(-((np.square(x-np.mean(sample)))/(2*var)))
    q_list.append(re)
   return q_list
   
 plot(xa=p(),xp=q(),func=mae,cr="#040348")
 plot(xa=p(),xp=q(),func=mse,cr="red")
 plot(xa=p(),xp=q(),func=huber,cr="green")


pb_n_mdp("carat",500)
