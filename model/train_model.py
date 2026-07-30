import pandas as pd

# Load the dataset
df = pd.read_csv("dataset/healthcare_dataset.csv")

# Display first 5 rows
print(df.head())

# Display dataset information
print(df.info())

# Display column names
print(df.columns)

# Display total number of rows and columns
print(df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Display unique diseases
print("\nUnique Diseases:")
print(df["Disease"].unique())

# Count diseases
print("\nDisease Counts:")
print(df["Disease"].value_counts())