import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.DataFrame({
    'Name': ['Olga', 'Maks', 'Slava'],
    'Age': [33, 23, 45]
})
#print(df)
sns.barplot(data=df,x='Name', y='Age')
plt.show()