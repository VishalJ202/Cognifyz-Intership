import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Dataset .csv")
df.head()
df.shape
df.columns
# df.info()
# df.isnull().sum()
df = df.dropna(subset = ['Cuisines'])
df.info()
df.isnull().sum()
df.shape
df['Aggregate rating'].head(10)
df['Aggregate rating'].describe()
df['Aggregate rating'].value_counts().sort_index()

# Histogram

plt.figure(figsize = (10,5))
sns.histplot(df['Aggregate rating'], bins=20, kde=True)
plt.title('Distribution of Aggregation Rating')
plt.xlabel('Aggregate Rating')
plt.ylabel('No of Resturants')
plt.show()

# Count Plot

plt.figure(figsize = (12,5))
sns.countplot(x='Aggregate rating', data=df)
plt.title('Count of Aggregate Rating')
plt.xticks(rotation=90)
plt.show()