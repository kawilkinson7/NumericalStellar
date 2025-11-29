#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Nov  9 15:33:01 2025

@author: kaitlinwilkinson
"""
import numpy as np
import matplotlib.pyplot as plt

#saying that xi is epsilon for better readability 
#Polytropic Models 
 #an equation that allows multpile solutions with different index numbers 
#NEED 
    #solve n=0,1,5 and COMPARE 
    #solve n=1.5 and n=3 
   
#Step 1 get rk4 set up again 
def rk4(dx_dy, x_0, y_0, h, steps, n):
#make lists for solutions
    x = x_0
    y = y_0
    y = np.array(y_0, dtype=float)
    sol_x = [x]
    sol_y = [y.copy()]
    steps = 850
    #For loop (getting solutions)
    for i in range(0, steps):
        k_1 = dx_dy(x,y, n)
        k_2 = dx_dy(x + h/2, y + h/2 * k_1, n)
        k_3 = dx_dy(x + h/2, y + h/2 * k_2, n)
        k_4 = dx_dy(x + h, y + h * k_3, n)
        
        
        sol_x.append(x)#add to list
        sol_y.append(y.copy())
      #make x change
        x = x+h
    #make y change 
        y = y + (h/6) * (k_1 + 2*k_2 + 2*k_3 + k_4)
        #print(i) #are you looping?
        #does it again for step number return np.array(sol_x), np.array(sol_y)
    return np.array(sol_x), np.array(sol_y)
# New stuff 

############
#anylitical (ANA) (Done)
#what's my radius range
ana_ep_range = np.arange(0.01, 8.0, 0.01)
#now have values for D_n 
ana_D_n_0 = 1 - ana_ep_range**2 /6
ana_D_n_1 =  np.sin(ana_ep_range)/ana_ep_range
ana_D_n_5 = (1+ana_ep_range**2/3)**(-1/2)
#these Variables have many points in them because it's using a range 
    #so these are our graphing points for ana 
#epsilon, D_n
#######

# u = dD/d_ep 
# D = density profile, dependent var 
        #FIND ME 
# ep is independent 
    #which will change by h
# u is dD/d_ep which is what i found 

import numpy as np

def f_poly(ep, y, n):
    D_n, u = y
    if ep == 0:
        du_d2 = 0
    else:
        du_d2 = -2/ep * u - D_n**n
    return np.array([u, du_d2])


#have solved the vars I need 
#now one more 
def LE_solver(n):
    ep_0 = 0.01   
    D_n0 = 1 - ep_0**2 / 6
    u_0 = -ep_0 / 3   # first derivative of D_n at ep = 0

    ep, sol = rk4(f_poly, ep_0, [D_n0, u_0], 0.01, 800, n)

    D_n = sol[:, 0]   #only want the d_n part without anything else 
    
    return ep, D_n

#ana plots 
# plt.plot(ana_ep_range, ana_D_n_0, color='red', label='Analytical Sol for n=0')

# plt.plot(ana_ep_range, ana_D_n_5, color= 'blue', label= "Analytical Sol for n =5 ") 

# plt.plot(ana_ep_range, ana_D_n_1, color= 'green', label= "Analytical Sol for n = 1") 

#comparing plot 
# plt.plot(ana_ep_range, ana_D_n_0, color='pink', label='Analytical Sol for n=0', marker ='+')

# plt.plot(ana_ep_range, ana_D_n_5, color= 'lightsteelblue', label= "Analytical Sol for n =5 ", marker = '+') 

# plt.plot(ana_ep_range, ana_D_n_1, color= 'palegreen', label= "Analytical Sol for n = 1", marker = '+') 


#now solving and plotting
    #numerically 
# ep, D_n = LE_solver(n=0)
# plt.plot(ep, D_n, color='red', label='n=0')  

# ep, D_n = LE_solver(n=1) 
# plt.plot(ep, D_n, color='green', label='n=1')  

# ep, D_n = LE_solver(n=5) 
# plt.plot(ep, D_n, color='blue', label='n=5')  

#Final Polytropes 
ep, D_n = LE_solver(n=1.5) 
plt.plot(ep, D_n, color='red', label='n=1.5')  

ep, D_n = LE_solver(n=3) 
plt.plot(ep, D_n, color='blue', label='n=1.3')  


plt.xlabel("Xi (ξ)")
plt.ylabel("D_n(ξ)")
plt.title('Solutions to the Lane-Emden Equation')
plt.grid(True)
plt.legend()
# plt.show()


