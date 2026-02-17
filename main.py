import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loads the CAN data from a CSV file
file_path = 'can_data.csv'
df = pd.read_csv(file_path)

# Displays basic information about the dataset
print(df.head())
# print("\nColumns:", df.columns)
# print("\nInfo:", df.info())
# print("\nSummary Statistics:\n", df.describe())


### 
# Data Cleaning and Preprocessing
###

# Converts timestamp to datetime format
df['timestamp'] = pd.to_datetime(df['timestamp'], unit='s') 

# Strip whitespace from column names 
df.columns = df.columns.str.strip()

# Handles object columns by converting them to string 
for col in df.select_dtypes(include=['object']).columns:
    df[col] = df[col].astype(str).str.strip()

# Remove duplicate rows
df = df.drop_duplicates()

# Identifies and drops columns that are almost constant or zeros
n_unique = df.nunique()
constant_cols = n_unique[n_unique <= 1].index.tolist()
df = df.drop(columns=constant_cols)

# Handles missing values for both numbers and objects columns
num_cols = df.select_dtypes(include=['number']).columns
df[num_cols] = df[num_cols].ffill().bfill()
obj_cols = df.select_dtypes(include=['object']).columns
df[obj_cols] = df[obj_cols].ffill().bfill()

# Sorts by time and resets index
df = df.sort_values('timestamp').reset_index(drop=True)

# Filters obvious outliers 
if 'RPM' in df.columns:
    df = df[df['RPM'] >= 0]  
if 'TPS' in df.columns:
    df = df[(df['TPS'] >= 0) & (df['TPS'] <= 100)]


print("\nShape after cleaning:", df.shape)
print(df.head())


### 
# Insights and Statistic Analysis
###

cols = ['RPM', 'TPS', 'MAP', 'Lambda', 'Driven Wheel Speed #1']
corr = df[cols].corr()
print(corr)

plt.figure(figsize=(6, 5))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Correlation between RPM, TPS, MAP, Lambda, and Wheel Speed")
plt.tight_layout()
plt.show()

df['t_sec'] = (df['timestamp'] - df['timestamp'].min()).dt.total_seconds().astype(int)

avg = df.groupby('t_sec')[['RPM', 'TPS', 'MAP']].mean().reset_index()
print(avg.head())


### 
# Graphs and Visualizations
###

# Line Plot over time
plt.figure(figsize=(10, 6))
plt.plot(avg['t_sec'], avg['RPM'], label='RPM', color='blue')
plt.plot(avg['t_sec'], avg['TPS'], label='TPS', color='green')
plt.plot(avg['t_sec'], avg['MAP'], label='MAP', color='red')

plt.xlabel('Time since start (seconds)')
plt.ylabel('Value')
plt.title('RPM, TPS, and MAP (averaged per second)')
plt.legend()
plt.tight_layout()
plt.show()


# Scatter plot RPM vs wheel speed
plt.figure(figsize=(8, 6))
sns.scatterplot(
    data=df,
    x='RPM',
    y='Driven Wheel Speed #1',
    alpha=0.4,
    s=15
)

plt.xlabel('Engine Speed (RPM)')
plt.ylabel('Driven Wheel Speed #1')
plt.title('RPM vs Driven Wheel Speed #1')
plt.tight_layout()
plt.show()