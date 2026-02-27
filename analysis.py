import pandas as pd

# Load Dataset
data = pd.read_csv('sales_data.csv')

# Total Sales for each product
data['Total_Sales'] = data[['January','February','March']].sum(axis=1)

# Average Sales
data['Average_Sales'] = data[['January','February','March']].mean(axis=1)

# Highest Sales
data['Highest_Sales'] = data[['January','February','March']].max(axis=1)

# Lowest Sales
data['Lowest_Sales'] = data[['January','February','March']].min(axis=1)

# Display Output
print(data)

# Save Output
data.to_csv('output.csv', index=False)
print("Sales Analysis Completed! Output saved as output.csv")