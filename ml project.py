#THIS ARE THE IMPORTANAT LIBRARIES
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# setting a style
sns.set(style="whitegrid")

df = pd.read_csv("student-por.csv")

# data preview
df.head()

# Shape of dataset
print("Dataset Shape:", df.shape)

# information of column
df.info()

df.isnull().sum()
df.describe()

#Univariate Analysis
plt.figure()
sns.histplot(df["G3"], bins=20, kde=True)
plt.title("Distribution of Final Grade (G3)")
plt.xlabel("Final Grade")
plt.ylabel("Count")
plt.show()

#Gender Distribution
plt.figure()
sns.countplot(x="sex", data=df)
plt.title("Gender Distribution")
plt.show()

#Gender Distribution
plt.figure()
sns.countplot(x="sex", data=df)
plt.title("Gender Distribution")
plt.show()

plt.figure()
sns.scatterplot(x="G2", y="G3", data=df)#G2 vs G3
plt.title("G2 vs Final Grade (G3)")
plt.show()

plt.figure()
sns.scatterplot(x="absences", y="G3", data=df)#Absences vs G3
plt.title("Absences vs Final Grade")
plt.show()

#Categorical Analysis
#School vs Final Grade
plt.figure()
sns.boxplot(x="school", y="G3", data=df)
plt.title("School vs Final Grade")
plt.show()

#Address (Urban/Rural) vs G3
plt.figure()
sns.boxplot(x="address", y="G3", data=df)
plt.title("Address Type vs Final Grade")
plt.show()

#Parental Education vs G3
plt.figure()
sns.boxplot(x="Medu", y="G3", data=df)
plt.title("Mother's Education vs Final Grade")
plt.show()

#Lifestyle Factors
#Alcohol Consumption vs Final Grade
plt.figure()
sns.boxplot(x="Walc", y="G3", data=df)
plt.title("Weekend Alcohol Consumption vs Final Grade")
plt.show()

#Study Time vs Final Grade
plt.figure()
sns.boxplot(x="studytime", y="G3", data=df)
plt.title("Study Time vs Final Grade")
plt.show()

#Correlation Analysis
#Correlation Matrix
corr = df.corr(numeric_only=True)
corr

#Heatmap
plt.figure(figsize=(14,10))
sns.heatmap(corr, cmap="coolwarm", annot=False)
plt.title("Correlation Heatmap")
plt.show()

#Top Correlated Features with G3
corr["G3"].sort_values(ascending=False)

