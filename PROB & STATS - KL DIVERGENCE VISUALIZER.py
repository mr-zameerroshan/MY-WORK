import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.widgets import Slider

tips = sns.load_dataset("tips").dropna()

#print(tips.describe())

bill = tips["total_bill"]

tip = tips["tip"]

def kl_div(col,n):
 
 sample = np.random.choice(col,size=n,replace=True)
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
   
   for key in dict_e_valncount.keys:
    count = dict_e_valncount["key"]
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
  def f():
   return p(sample)*np.log((p(sample))/(q(sample)))

  # def divgpq():
  #  ing = np.sum(p()*np.log(p()/q()))/len(sample)
        #since,b-a is width of interval and 
        #         we are considering whole interval which is 1 (0 to 1)
  #  return ing
 
  def plot():
   plt.gca.clear()
   plt.plot(col,f())
   plt.plot(col,q())
   plt.fill_between(
                    col,
                    p(),
                    q(),
                    color = "red",
                    alpha = .4
                    )
   plt.gcf.canvas.draw_idle()
   plt.show()
  slider = Slider(col,
                  ax=plt.axes([]),
                  valmin = 1,
                  valmax= 1000,
                  valinit=500,
                  valstep= 1   
                    )
  def slider_update(val):
   kl_div(tip,val)
   
  slider.on_changed(slider_update)
  
kl_div(tip,500)





