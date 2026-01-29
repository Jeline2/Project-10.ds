#Load Basic Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')
#Reading the csv file
df=pd.read_csv("Heart.csv")
#Display first few rows
df.head()
#Display dataset shape
df.shape
#Display descriptive satistics
df.describe()
#Check for null values
df.isnull().sum()
#display dataset information
print(df.info())
#Create Histograms
df.hist(Figsize=(12,12), layout=(5,3))

# Create box and whiskers plots
df.plot(Kind='box',subplots=True,layout=(5,3),figsize=(12,12))
plt.show()
# Create barplot
sns.barplot(data=df,x='sex',y='chol',hue='target',palette='spring')
#Display value count for sex column
df['sex'].value_counts()
#Display value count for tagrget column
df['target'].value_counts()
#Display value counts for thal column
df['thal'].value_counts()
#Create correlation heatmap
plt.figure(figuresize=(20,10))
sns.heatmap(df.corr(),annot=True, cmap='terrain')
#create countplot for sex vs target
sns.countplot(x='sex',data=df,palette='husl',hue='target')
#create countplot for target
sns.countplot(x="target",palette="BuGn",data=df)
#create countplot for cs vs target
sns.countplot(x="ca",hue"Target",data=df)

