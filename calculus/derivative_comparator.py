import matplotlib.pyplot as plt
import numpy as np

class DerivativeComparator:
    h= 1e-6
    def __init__(self,x):
   
       self.x  = x 

    def y(self,x):
        return np.sin(x)
    
    def dy(self,x):
        return np.cos(x)
    
    def df(self,x):
        return (self.y(x+self.h) - self.y(x-self.h)) / (2*self.h)
    
    def plotting(self,x):
        x = self.x
        y = self.y
        dy = self.dy 
        df = self.df  
        fig,ax = plt.subplots()

        
        derivatives = [y(x),dy(x),df(x)]
        colors = ["#00E8D5","#F10505","#BF00FF"]
        labels = ["curve","analytical derivative","numerical derivative"]

        for d,c,l in zip(derivatives,colors,labels):
         ax.plot(x,d,color=c,label =l)
        plt.grid(True)
        plt.legend()
        plt.show()
x = np.linspace(-1,1,10)
obj = DerivativeComparator(x)
obj.plotting(x)