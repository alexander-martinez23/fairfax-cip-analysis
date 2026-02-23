import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("fairfax_cip.csv")

category_counts = df['CATEGORY'].value_counts()

top5 = category_counts.head(5)

plt.figure()
top5.plot(kind='bar')
plt.title("Top 5 Fairfax CIP Project Categories")
plt.xlabel("Category")
plt.ylabel("Number of Projects")
plt.tight_layout()
plt.show()