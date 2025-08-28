import matplotlib.pyplot as plt
from ternary_diagram import TernaryDiagram
import pandas as pd
import os
import numpy as np
import pylab

fig, axes = plt.subplots(1, 1, dpi=400, facecolor='white', figsize=(8,5))
df_contour = pd.read_csv("mixvalData_3Phase_0.05.txt" , delim_whitespace=True)
df_contour.columns = ["Air", "Water","Cyanophenol","z","r"]
df_contour["z"] = np.log10(df_contour["z"])


materials = df_contour.columns[0:3]
td1 = TernaryDiagram(materials=materials)
# td1.contour(vector=df_contour[materials], z=df_contour['z'])
td1.scatter(vector=df_contour[materials])
pylab.savefig('figure_ternary_diagram_scatter.png')