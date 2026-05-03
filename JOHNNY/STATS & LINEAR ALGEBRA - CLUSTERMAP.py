import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset("diamonds").dropna()

usd = df["price"].sort_values()

print(df.dtypes)
class clustermap():
 clusterss = []
 #calculating distance matrix
 def dm():
  dmi = []

  for i,p in  zip(range(len(usd)),usd):
      
       a = np.abs(p[i]-p)
       dmi.append(a)
  dmf = np.array(dmi)
  return dmf
 
 def minio(self,arr,wh):
  
  #fltering out 0 for argmin
  #condition
  mask = arr > 0

  #coordinates of masked elements
  coords = np.argwhere(mask)

  #values after filteraton
  values = arr[mask]


  #index of the min the in masked array i,e.values
  min_idx_wrt_values = np.argmin(values)

  #mapping back to the coordinates of min value w.r.to og array
  og_arr_min_idx = coords[min_idx_wrt_values]

  if wh == "val":
   return min_idx_wrt_values
  
  elif wh == "coord":
    return og_arr_min_idx
  

 def unpack_all(self,obj):
    if isinstance(obj, tuple):
        for item in obj:
            yield from self.unpack_all(item)
    else:
        yield obj
  
#  def unpack_with_index(self,obj, path=()):
#     if isinstance(obj, (list, tuple)):
#         for i, item in enumerate(obj):
#             yield from self.unpack_with_index(item, path + (i,))
#     else:
#         yield path, obj

 #clustering
 def clusters(self,arr):
  mlist = clustermap.clusterss
   # print(og_arr_min_idx)
  r = self.minio(arr,"coord")[0]
  c = self.minio(arr,"coord")[1]

  for i in range(arr.shape[1]):
     arr[r][i] = np.min([arr[r][i],arr[c][i]])
     if c != (arr.shape[0] - 1) :
      while (i+c) != (arr.shape - 1):
       arr[c+i][i] = arr[c+i+1][i]
  
  for i in range(len(mlist-1)):
    o = self.unpack_all(mlist[i])
    if usd[r] in o:
      mlist.append((mlist[i],usd[r]))
    elif usd[c] in o:
      mlist.append((mlist[i],usd[c]))
    else:
      mlist.append((usd[r],usd[c]))

  # for p,o in list(self.unpack_with_index(obj=mlist)):
  #   if o == usd[r]:
  #     mlist.append((mlist[p[0]],usd[r]))     
  #   elif o == c:
  #     mlist.append((mlist[p[0]],usd[c]))
  #   else:
  #     mlist.append((usd[r],usd[c]))   
     
 while minio(dm(),"val") != np.max(dm()):
   clusters(dm())

 def ringa(self,iter):
    mlist = clustermap.clusterss
    mm_list = np.array([])
    for i in range(len(mlist-1)):
     o = self.unpack_all(mlist[i])
     mm_list = np.append(mm_list,(np.min(o) +0.5,np.max(o)+0.5))
    return mm_list[iter] 
     
 def plotting(self,iter):
   min,max = self.ringa(iter)
   x = np.linspace(min,max,400)
   x= np.append(x,x[0])
   ax,fig = plt.subplot_mosaic(["left"],["right"])
   ax["left"].scatter(usd,usd)
   ax["left"].plot(x,x)