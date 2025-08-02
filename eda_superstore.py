# --- Step 1: Import Required Libraries ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Optional: Set styles for charts
sns.set(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# --- Step 2: Load and Understand the Data ---

# Load the cleaned CSV
df = pd.read_csv("cleaned_superstore.csv")

# Show top 5 rows
print("\nTop 5 Rows:")
print(df.head())

# Data types and non-null counts
print("\nInfo:")
print(df.info())

# Summary statistics
print("\nDescription:")
print(df.describe())

# Unique value counts for each column
print("\nUnique Values per Column:")
for col in df.columns:
    print(f"{col}: {df[col].nunique()} unique values")

# --- Step 3: Explore Missing Values and Fix Data Types ---

# 1. Check for missing values
print("\nMissing Values per Column:")
print(df.isnull().sum())

# 2. Check column data types
print("\nColumn Data Types:")
print(df.dtypes)

# 3. Convert 'Order Date' and 'Ship Date' to datetime format if present
if 'Order Date' in df.columns:
    df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
if 'Ship Date' in df.columns:
    df['Ship Date'] = pd.to_datetime(df['Ship Date'], errors='coerce')

# Confirm changes
print("\nAfter Date Conversion:")
print(df[['Order Date', 'Ship Date']].head())

# --- Step 4: Summary Statistics and Unique Values ---

# 1. Basic descriptive statistics (only for numeric columns)
print("\nSummary Statistics:")
print(df.describe())

# 2. Show number of unique values per column
print("\nUnique Values per Column:")
print(df.nunique())

# 3. Preview a few rows again (optional)
print("\nSample Data:")
print(df.head(3))

# --- Step 5: Outlier Detection and Visualizations ---

import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set(style="whitegrid")

# List of numeric columns to analyze
numeric_cols = ['Sales', 'Quantity', 'Discount', 'Profit']

# Boxplots for Outlier Detection
for col in numeric_cols:
    plt.figure(figsize=(6, 4))
    sns.boxplot(x=df[col], color='skyblue')
    plt.title(f'Boxplot of {col}')
    plt.tight_layout()
    plt.savefig(f'plots/boxplot_{col.lower()}.png')  # Save to folder
    plt.close()

# Histograms for Distribution
for col in numeric_cols:
    plt.figure(figsize=(6, 4))
    sns.histplot(df[col], bins=30, kde=True, color='lightgreen')
    plt.title(f'Distribution of {col}')
    plt.tight_layout()
    plt.savefig(f'plots/histogram_{col.lower()}.png')
    plt.close()

print("\n Outlier detection and distribution plots saved in 'plots/' folder.")

# --- Step 6: Correlation Heatmap ---

# Compute correlation matrix
corr_matrix = df[['Sales', 'Quantity', 'Discount', 'Profit']].corr()

# Plot heatmap
plt.figure(figsize=(6, 5))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", square=True)
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.savefig('plots/correlation_heatmap.png')
plt.close()

print("\n Correlation heatmap saved to 'plots/correlation_heatmap.png'")
