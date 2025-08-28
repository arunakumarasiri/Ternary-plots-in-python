
import numpy as np
import pandas as pd


df = pd.read_csv("mixvalData_3Phase_0.02.txt", delim_whitespace=True , header=None)
df.columns = ['air', 'water' , 'cyanophenol' , 'error']

# air, water, cyano, error

air = np.array(df['air'])
water = np.array(df['water'])
cyanophenol = np.array(df['cyanophenol'])
error = np.array(df['error'])




mixvaldatafrac = []
mixvaldataerror = []
indexlist = []

listair = []
listwater =[]
listcyano = []

'''
i = 1
step = 0.1

thelist = []

for facAir in np.arange(0,1+step,step):
    for facWater in np.arange(0,(1-facAir+step) , step):
        for facCyano in np.arange(0,(1-facAir-facWater+step),step):
            if facAir+facWater+facCyano == 1.:
                thelist.append(1)

                mixvaldatafrac.append(f"{facAir}" + " " + f"{facWater}" + " " + f"{facCyano}")
                # mixvaldataerror.append(error)
                indexlist.append(i)
                listair.append(facAir)
                listwater.append(facWater)
                listcyano.append(facCyano)

                i += 1

air = np.array(listair)
water = np.array(listwater)
cyanophenol = np.array(listcyano)

# print(air+water+cyanophenol)
print(len(air))


'''


'''

import plotly.figure_factory as ff
import numpy as np
Al = air
Cu = water
Y = cyanophenol
# synthetic data for mixing enthalpy
# See https://pycalphad.org/docs/latest/examples/TernaryExamples.html
enthalpy = np.log10(error)
fig = ff.create_ternary_contour(np.array([Al, Y, Cu]), enthalpy,
                                pole_labels=['Air', 'Cyanophenol', 'Water'],
                                interp_mode='cartesian',
                                ncontours=20,
                                colorscale='Viridis',
                                showscale=True,
                                title='Error for the ternary system')
fig.show()



'''






'''

import matplotlib.pyplot as plt
from ternary_diagram import TernaryDiagram
import pandas as pd
import os
import matplotlib.pyplot as plt
from ternary_diagram import TernaryDiagram

fig, ax = plt.subplots(facecolor='w')   # The background color is sometimes transparent in jupyter notebooks, so set facecolor 'white'.
td = TernaryDiagram(['Li2O', 'La2O3', 'TiO2'], ax=ax)   # You can set `ax` to select which axes to draw. If not, 
td.scatter(vector = [[1, 1, 1], [1, 2, 3]], z = [0, 1])
td.scatter(vector = [[2, 1, 3], [3, 2, 1]], marker = 's', c = '#022c5e', s = 30)    # You can set some options in matplotlib.pyplot.scatter like `marker`, `c` etc.
td.plot([[1, 1, 1], [1, 2, 3]], color = 'black')  # You can set some options in matplotlib.pyplot.plot like `lw`, `c`, and so on.
fig.savefig('figure.png', dpi = 144)
'''


print(df[['error']].idxmin())
# print(df['error'].min())