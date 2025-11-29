#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  2 12:55:05 2025

@author: kaitlinwilkinson
"""
import matplotlib.pyplot as plt


#k4 method 
#have four functions that rely on each other to add to get my next y 

#first get my ODE (eq 1, 2, 3)
def dx_dy(x,y):
    return((1+x)/(1-y**2))#CHANGE HERE 
# -----

#since have function now define the solving part 
    #define what's in rk4 and then loop the function
def rk4(dx_dy, x_0, y_0, h, steps):
#make lists for solutions
    x = x_0
    y = y_0
    sol_x = [x]
    sol_y = [y]
    #For loop (getting solutions)
    for i in range(0, steps):
        k_1 = dx_dy(x,y)
        k_2 = dx_dy(x + h/2, y + h/2 * k_1)
        k_3 = dx_dy(x + h/2, y + h/2 * k_2)
        k_4 = dx_dy(x + h, y + h * k_3)
        sol_x.append(x)
        sol_y.append(y)
      #make x change
        x = x+h
    #make y change 
        y = y + (h/6) * (k_1 + 2*k_2 + 2*k_3 + k_4)
        #print(i) #are you looping?
    return sol_x, sol_y
#Now can add values and run it all 
    #i need x_0, y_0, h, and step num (dx_dy is above)
steps = 10

#eq 3 
h = 0.1
x_0 = 2
y_0 = 3 
#dx_dy = (1+x)/(1-y**2)

    #eq 2 
# h = 0.1
# x_0 = 0
# y_0 = 1
#dx_dy = y+((x**2+y**2)**(1/2))

    #eq 1
# h = 0.05
# x_0 = 2
# y_0 = 1 
#dx_dy = 2*x**2+3*y**2-2

#do it (and adds to list)
sol_x, sol_y = rk4(dx_dy, x_0, y_0, h, steps)

print("Y,", sol_y)
print("X,", sol_x)
# have solutions and want to graph them 
plt.plot(sol_x, sol_y, marker="+", color= 'red', ls="dotted") #this is the only line 
plt.xlabel("Solutions for x (x+h)")
plt.ylabel("Solutions for y")
plt.title("Solutions for eq 3 using the rk4 solving method")
plt.show() 
    
    