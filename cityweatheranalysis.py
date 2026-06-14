import pandas as pd
import numpy as np

file = pd.read_csv(r"C:\DataScience\city_data.csv")


file.info()
print(file["Temp"].max())
print(file["Rain"].mean())
print(file["Temp"]>30)

