import matplotlib.pyplot as plt
from ternary_diagram import TernaryDiagram
import pandas as pd
import pylab
import numpy as np


step = "0.05"
propertytoplot = "r" # z- error, r, n, k


fig, axes = plt.subplots(1, 1, dpi=400, facecolor='white', figsize=(8,5))
df_contour = pd.read_csv(f"faddeeva_global_0.05.txt" , delim_whitespace=True , header=None)
df_contour.columns = ["Air", "Water","Cyanophenol","z","r", "n", "k"]


df_contour['Air'] = df_contour['Air'].round(5)
df_contour['Water'] = df_contour['Water'].round(5)
df_contour['Cyanophenol'] = df_contour['Cyanophenol'].round(5)


# df_contour = df_contour.round(5)


df_contour['Air'] = df_contour['Air'].abs()
df_contour['Water'] = df_contour['Water'].abs()
df_contour['Cyanophenol'] = df_contour['Cyanophenol'].abs()


colsz = ['z']
df_contour[df_contour[colsz] > 0.27] = 1.
df_contour[df_contour[colsz] <= 0.27] = 0.

print((df_contour["z"]).max())

# df_contour["z"] = np.log10(df_contour["z"])

materials = df_contour.columns[0:3]
td1 = TernaryDiagram(materials=materials)
td1.contour(vector=df_contour[materials], z=df_contour[f'{propertytoplot}'])
pylab.savefig(f'figure_ternary_diagram_{propertytoplot}_{step}.png')


'''
# df_mono_scatter = pd.read_csv(fpath_mono_scatter)
# display(df_contour.head(), df_mono_scatter.head())
# plt.show()
'''

print((df_contour.iloc[df_contour["r"].idxmin()]['Air']),(df_contour.iloc[df_contour["r"].idxmin()]['Water']),(df_contour.iloc[df_contour["r"].idxmin()]['Cyanophenol']))

print((df_contour.iloc[df_contour["z"].idxmax()]['Air']),(df_contour.iloc[df_contour["z"].idxmax()]['Water']),(df_contour.iloc[df_contour["z"].idxmax()]['Cyanophenol']))

print(df_contour['r'].min())

print(df_contour)

# print(df_contour.iloc[df_contour["z"].idxmin()]['Air'])