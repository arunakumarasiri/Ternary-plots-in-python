import plotly.figure_factory as ff
import numpy as np
# import plotly.io as pio
# pio.renderers.default = "vscode"

step = "0.01"

import pandas as pd

df_contour = pd.read_csv(f"mixvalData_3Phase_{step}.txt" , delim_whitespace=True , header=None)
df_contour.columns = ["Air", "Water","Cyanophenol","z","r"]
df_contour = df_contour.round(2)
df_contour = df_contour.abs()
df_contour["z"] = np.log10(df_contour["z"])

# Air, Water,Cyanophenol,z,r = np.loadtxt(f"mixvalData_3Phase_{step}.txt",unpack=True)

# Air_arr = np.asarray(Air)
# Air_arr = np.round(Air_arr,2)

# Water_arr = np.asarray(Water)
# Water_arr = np.around(Water_arr, 2)

# Cyanophenol_arr = np.asarray(Cyanophenol)
# Cyanophenol_arr = np.around(Cyanophenol_arr, 2)


# Al = np.array([0. , 0. , 0., 0., 1./3, 1./3, 1./3, 2./3, 2./3, 1.])
# Cu = np.array([0., 1./3, 2./3, 1., 0., 1./3, 2./3, 0., 1./3, 0.])
# Y = 1 - Al - Cu
# synthetic data for mixing enthalpy
# See https://pycalphad.org/docs/latest/examples/TernaryExamples.html
# enthalpy = 2.e6 * (Al - 0.01) * Cu * (Al - 0.52) * (Cu - 0.48) * (Y - 1)**2 - 5000

fig = ff.create_ternary_contour(np.array([df_contour["Air"], df_contour["Water"], ((1-df_contour["Air"]-df_contour["Water"]).abs()).round(0)]), df_contour["z"],
                                pole_labels=['Al', 'Y', 'Cu'],
                                interp_mode='cartesian',
                                ncontours=20,
                                colorscale='Viridis',
                                showscale=True,
                                title='Mixing enthalpy of ternary alloy')
fig.show()