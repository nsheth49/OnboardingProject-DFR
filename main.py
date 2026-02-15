import pandas as pd
import matplotlib.pyplot as plt

# Loads the CAN data from a CSV file
file_path = 'can_data.csv'
df = pd.read_csv(file_path)

# Displays basic information about the dataset
print(df.head())
print("\nColumns:", df.columns)
print("\nInfo:", df.info())
print("\nSummary Statistics:\n", df.describe())

