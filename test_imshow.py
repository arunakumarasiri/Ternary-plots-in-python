import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import plotly.io as pio
import plotly.express as px 
import plotly.figure_factory as ff
import numpy as np

df_contour = pd.read_csv(f"faddeeva_global_0.05.txt" , delim_whitespace=True , header=None)
df_contour.columns = ["Air", "Water","Cyanophenol","z","r", "n", "k"]
# df_contour["z"] = np.log10(df_contour["z"])
df_contour = df_contour.sort_values(by=["r"])



df_contour['Air'] = df_contour['Air'].round(5)
df_contour['Water'] = df_contour['Water'].round(5)
df_contour['Cyanophenol'] = df_contour['Cyanophenol'].round(5)


# df_contour = df_contour.round(5)


df_contour['Air'] = df_contour['Air'].abs()
df_contour['Water'] = df_contour['Water'].abs()
df_contour['Cyanophenol'] = df_contour['Cyanophenol'].abs()



Air = df_contour['Air']
Water = df_contour['Water']
Cyanophenol = df_contour['Cyanophenol']
# synthetic data for mixing enthalpy
# See https://pycalphad.org/docs/latest/examples/TernaryExamples.html
error = df_contour['z']
r = df_contour['r']

fig = ff.create_ternary_contour(np.array([Air, Water, Cyanophenol]), r,
                                pole_labels=['Air', 'Water', 'Cyanophenol'],
                                interp_mode='cartesian',
                                ncontours=20,
                                colorscale='Viridis',
                                showscale=True,
                                title='R map')



# pio.write_image(fig, "test.svg", width=1.5*300, height=0.75*300, scale=1)
# fig.write_image(fig, "test.svg", width=1.5*300, height=0.75*300, scale=1)
# export as static image 
# pio.write_image(fig, "op.png")
#save a figure of 300dpi, with 1.5 inches, and  height 0.75inches
fig.show()