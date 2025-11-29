#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 24 10:34:26 2025
@author: kaitlinwilkinson
"""

import pandas as extract

table = extract.read_csv(
    '/Users/kaitlinwilkinson/Library/Mobile Documents/com~apple~CloudDocs/UM_Desktop/NUM_363/Sun_starmodl_py.dat',
    delim_whitespace=True,    
    skiprows=16, 
    usecols=[0,1,2,3,4]
)

table.columns = ['r', 'Qm', 'L_r', 'T', 'P']

#print(table)

#NOW MAKE GRAPH 

import matplotlib.pyplot as plt

 
plt.figure()
# (1) Mass is listed as Qm = 1.0 - M_r/Mtot, where Mtot = 1.989e+33
    #need to edit the Q_m collum 
    #so make variables of them 
r_mass = table['r']
Q_m = table['Qm']
Mass_g = (1- Q_m)* 1.989e+33

plt.plot(r_mass, Mass_g, color = 'orange')
#plt.plot(table['r'], table['T'], color= 'blue')
plt.xlabel('r (cm)')
plt.ylabel('Mass (g)')
plt.title("Vega like Star's Radius vs Mass ")
plt.grid(True)
#plt.show()


#FINAL PART 
 #getting rows 
 #ended up looking at the 50 percent L by hand 
bottom_row = table.iloc[-2]
print(bottom_row, 'SUN')


