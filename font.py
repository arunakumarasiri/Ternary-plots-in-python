import matplotlib.pyplot as plt
from ternary_diagram import TernaryDiagram
import pandas as pd
import pylab
import numpy as np
import matplotlib.font_manager
from matplotlib import rcParams


from matplotlib import font_manager

# font_dirs = ['C:/Users/aruna/Desktop/font/']

# for i in font_dirs:
#     print ('somethinmg')

# font_files = font_manager.findSystemFonts(fontpaths=font_dirs)

# for font_file in font_files:
#     font_manager.fontManager.addfont(font_file)

# # set font
# plt.rcParams['font.family'] = 'Comic Sanss'


plt.rcParams['font.family'] = 'Avenir Next Cyr'


plt.figure(figsize=(16, 8))
# plt.plot(df['Date'], df['Sales'], c='#087E8B', lw=3)
# plt.scatter(df['Date'], df['Sales'], c='#087E8B', s=200)
plt.title('Company X profit for 2019 and 2020', size=20)
plt.xlabel('Time Period', size=14)
plt.ylabel('Profit (Millions of US dollars)')
plt.show()