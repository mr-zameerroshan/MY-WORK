import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.animation import FuncAnimation

f1 = np.random.randint(0,10,20)

f2 = np.random.randint(0,10,20)

x0 = np.stack((f1,f2),axis=1)

w = np.array([[0],[0]])
b = 0
neta = 0.1
# bd_list = []

class decisionboundaryplotter():


    def __init__(self,x):
        self.x = x

    # def bndry():
     
     # def md_p(x,y): 
     #    fx = w*x + b
     #    c = y*fx    
     #    bd_list.append(c)

    def bu(self,y):
        b += self.neta*y

    def wu(self,x,y):
        w += self.neta*y*x

    def bd(self,x,y):
        x2 = (-self.bu(y) - (self.wu(x,y)[0]*x[0]))/ self.wu(x,y)[1]
        return x2
    
    def mg(self,x,y):
        m1 = ((-self.bu(y) - (self.wu(x,y)[0]*x[0]))/ self.wu(x,y)[1]) - 1
        m2 = ((-self.bu(y) - (self.wu(x,y)[0]*x[0]))/ self.wu(x,y)[1]) + 1
        return m1,m2
        
    def sample(x):
        return np.random.choice(x,size=1,replace=False) 

    def Plot(self,x,y):
      ax,fig = plt.subplots()
      fig.set_xlim(-12,12)
      fig.set_ylim(-12,12)
      ax.plot(x[0],self.bd(x,y),color="red")
      ax.plot(x[0],self.bd(x,y)+1,color="black",linestyle="--") 
      ax.plot(x[0],self.bd(x,y)-1,color="black",linestyle="--")
      fig.fill_between(x,self.mg(x,y)[0],self.mg(x,y)[1])
      ax.scatter(self.sample(f1),self.sample(f2))
    
    updating = FuncAnimation(
                             fig = plt.gcf(),
                             func = Plot,
                             iter =  x0.shape[0] - 1
     )
    
    