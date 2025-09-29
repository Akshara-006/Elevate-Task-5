import pandas as pd

df = pd.read_csv(r'C:\Users\Lenovo\Downloads\Python Code\elevates4\sales_data.CSV')

df.head()

df.info()

df.describe()

region_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)

product_sales = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)

import matplotlib.pyplot as plt
import seaborn as sns

region_sales.plot(kind='bar', title='Total Sales by Region', figsize=(8,5))
plt.ylabel('Sales Amount')
plt.show()

product_sales.plot(kind='barh', title='Total Sales by Product', figsize=(8,5), color='skyblue')
plt.xlabel('Sales Amount')
plt.show()

df['Date'] = pd.to_datetime(df['Date'])
monthly_sales = df.groupby(df['Date'].dt.to_period('M'))['Sales'].sum()

monthly_sales.plot(title='Monthly Sales Trend', figsize=(10,5))
plt.ylabel('Sales')
plt.show()