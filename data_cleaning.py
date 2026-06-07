import pandas as pd

# Load dataset
df = pd.read_csv('sales_data.csv')

print("Original Data:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing Sales values with average sales
df['Sales'] = df['Sales'].fillna(df['Sales'].mean())

# Save cleaned data
df.to_csv('cleaned_sales_data.csv', index=False)

# Generate report
report = f"""
Total Records: {len(df)}
Total Sales: {df['Sales'].sum()}
Average Sales: {df['Sales'].mean()}
"""

with open('report.txt', 'w') as file:
    file.write(report)

print("\nData cleaned successfully!")
print(report)