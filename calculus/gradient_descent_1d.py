import numpy as np
import matplotlib.pyplot as plt

plt.style.use("dark_background")
fig,ax = plt.subplots()


x = np.linspace(-5,5,400)

#curve to be plotted
def y(x):
 return x**2 + 2*x + 1


h  = 1e-6
#computing derivative of 
def dy(x):
   return (y(x+h) - y(x-h) )/ (2*h)


#point at which the slope to be drawn
xP = .25 
yP = y(xP)

#slope of the tangent
m = dy(xP)

#y co-ordinates of tangent line
t_y = m*(x-xP) + yP

#ploting the curve
ax.plot(x,y(x),color = "#00E8D5",label = "curve")

#ploting the tangent line to the curve
ax.plot(x,t_y,color="#F10505",label="tangent")

#CALCULATING GRADIENT DESCENT
xs = np.array([])
x0 = 2.25
learn_rt = 0.01

#no.of iterations
iter_s = 40

#looping to evaluate and add gradient decent to the list
for _ in range(40):
  x0 = x0 - learn_rt*dy(x0)
  xs = np.append(xs,x0)

#converting list to an np array since a list can't be scaled 
# xs = np.array(xs)
ax.scatter(xs,y(xs),marker="x",color="#F8761F")

print(xs)
n = xs.size
#plotting 
for i in range(n-1):
 ax.annotate("",xy=(xs[i+1],y(xs[i+1])),xytext=(xs[i],y(xs[i])),
              arrowprops=dict(arrowstyle="->",connectionstyle="arc3,rad=.3",color="#EFF16A"))


plt.grid(True)
plt.legend()
plt.show()