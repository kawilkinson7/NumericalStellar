#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  2 09:29:19 2025

@author: kaitlinwilkinson
"""
import matplotlib.pyplot as plt


#Euler's Formula 
#have four terms
    #the function itself, dx/dy
    #Step size, h
    #the values give, x and y 
#but then there are the number of steps we want to do 
    


    #want to define dx/dy later 
    #and all the other values will change. 
#how many values are we saving and how to save in order to graph 
    #need the solutions of dx/dy and y 
    

    

def solve_Euler(h, x_0, y_0, dy_dx, step_num):

    #starting with these things 
    x = x_0  #what we are stepping up by 
    y = y_0 
    sol_y = [y] #saving as lists 
    sol_x = [x]

    # now we need to apply the method 
    for i in range(0, step_num):
        y =  dy_dx(x,y)*h+y
    #how much x change? 
        x = x+ h
    #now add these to list 
        sol_y.append(y)  
        sol_x.append(x)
        print(i)
    #don't I also want to save the value of dx/dy 
        # no i don't think so 
    return sol_x, sol_y
#okay now turn dy_dx a function that x and y can be plugged into 
def dy_dx(x,y):
    return( (1+x)/(1-y**2)) 
#CHANGE HERE FOR EQS 

#values for each equation 
step_num= 10 #can't be sci not 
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

#do the thing 
sol_x, sol_y = solve_Euler(h, x_0, y_0, dy_dx, step_num)

print(sol_y)

# have solutions and want to graph them 
plt.plot(sol_x, sol_y, marker="+", color= 'red', ls="dotted") #this is the only line 
plt.xlabel("Solutions for x (x+h)")
plt.ylabel("Solutions for y")
plt.title("Solutions for eq 3 using Euler's solving method")
plt.show()


