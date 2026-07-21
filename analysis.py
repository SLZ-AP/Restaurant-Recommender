import pandas as pd

print(pd.__version__)
from restaurants import restaurants

df = pd.DataFrame(restaurants)
print(df.head())