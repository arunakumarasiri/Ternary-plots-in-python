# Air, water, cyanophenol

import matplotlib.pyplot as plt
from ternary_diagram import TernaryDiagram
import pandas as pd
import pylab
import numpy as np


# find the negative data points 
# do something to take care of them separately 


# calculate the cyanophenol ratio 
# calculate the difference between R1 and R2
# plot the data 


# step = "0.05"
propertytoplot = "Diff" # z- error, r


fig, axes = plt.subplots(1, 1, dpi=400, facecolor='white', figsize=(8,5))
df_contour = pd.read_csv(f"rvalues.txt" , delim_whitespace=True , header=None)
df_contour.columns = ["Air", "Water","R1","R2"]

cyanoFrac = 1 - df_contour['Air'] -  df_contour['Water']
# rValDiff =(df_contour['R2'].abs() - df_contour['R1'].abs()).abs()
rValDiff =(df_contour['R2'] - df_contour['R1']).abs()


df_contour.insert(loc=2,
          column='Cyanophenol',
          value=cyanoFrac)

df_contour.insert(loc=5,
          column='Diff',
          value=rValDiff)

print(df_contour)
df_contour = df_contour.round(3)
# df_contour = df_contour.abs()
# print((df_contour["z"]).max())
# df_contour["Diff"] = np.log10(df_contour["Diff"])

materials = df_contour.columns[0:3]
td1 = TernaryDiagram(materials=materials)
td1.contour(vector=df_contour[materials], z=df_contour[f'{propertytoplot}'])
pylab.savefig(f'figure_ternary_diagram_Peter_{propertytoplot}.png')

# calculate R values

# 0.2352 cos
# 0.09206 cos^3

# print((df_contour.iloc[df_contour["z"].idxmin()]['Air']),(df_contour.iloc[df_contour["z"].idxmin()]['Water']),(df_contour.iloc[df_contour["z"].idxmin()]['Cyanophenol']))
