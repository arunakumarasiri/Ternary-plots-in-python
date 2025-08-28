import matplotlib.pyplot as plt
# from ternary_diagram import TernaryDiagram
import pandas as pd
import pylab
import numpy as np

# Created this file to obtain the limits of the error corresponding to the a range of R values

# pylab.rc('font', size=8)
# fig = pylab.figure(figsize=(4., 4.))
# ax1 = fig.add_subplot(111)

# step = "0.05"
# propertytoplot = "r" # z- error, r, n, k


df_contour = pd.read_csv(f"faddeeva_global_0.05.txt" , delim_whitespace=True , header=None)
df_contour.columns = ["Air", "Water","Cyanophenol","z","r", "n", "k"]
# df_contour["z"] = np.log10(df_contour["z"])
df_contour = df_contour.sort_values(by=["r"])


# ax1.plot(df_contour["r"],df_contour["z"], 'k', lw=.7, label = 'error')
# ax1.set_ylabel('error')
# ax1.set_xlabel('R')
# ax1.legend()
# fig.set_tight_layout(True)
# pylab.savefig('Peter.png', dpi=300)

# Fixing random state for reproducibility
np.random.seed(19680801)

plt.subplot(111)
# plt.imshow(np.random.random((100, 100)))
plt.imshow(df_contour["r"],df_contour["z"])

plt.subplots_adjust(bottom=0.1, right=0.8, top=0.9)
cax = plt.axes((0.85, 0.1, 0.075, 0.8))
plt.colorbar(cax=cax)

plt.show()
