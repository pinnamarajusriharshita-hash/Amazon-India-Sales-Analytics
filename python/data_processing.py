import pandas as pd
from pathlib import Path

# Load CSV dataset using a relative path
data_path = Path(__file__).resolve().parents[1] / "data" / "Amazon_Sales_Cleaned.csv"
df = pd.read_csv(data_path)

# Display first five records
print(df.head())

# Display number of rows and columns
print(df.shape)

# Check data types and dataset information
df.info()

# Count missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Replace missing categorical values with UNKNOWN
df["ship-city"] = df["ship-city"].fillna("UNKNOWN")
df["ship-state"] = df["ship-state"].fillna("UNKNOWN")
df["Courier Status"] = df["Courier Status"].fillna("UNKNOWN")

# Check missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Remove extra spaces and convert locations to uppercase
df["ship-city"] = df["ship-city"].str.strip().str.upper()
df["ship-state"] = df["ship-state"].str.strip().str.upper()

# Display standardized locations
print("\nStandardized Location Data:")
print(df[["ship-city", "ship-state"]].head())

# Convert column names to lowercase and remove extra spaces
df.columns = df.columns.str.strip().str.lower()

# Replace spaces and hyphens with underscores
df.columns = df.columns.str.replace(" ", "_")
df.columns = df.columns.str.replace("-", "_")

# Rename date column to match MySQL
df = df.rename(columns={"date": "order_date"})

# Display updated column names
print("\nUpdated Column Names:")
print(df.columns.tolist())

# Convert text into date format
df["order_date"] = pd.to_datetime(
    df["order_date"], format="%Y-%m-%d"
).dt.date

# Display converted dates
print("\nConverted Dates:")
print(df["order_date"].head())

# Check for missing dates
print("\nMissing Dates:")
print(df["order_date"].isnull().sum())

# Import libraries for MySQL connection
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from getpass import getpass

# Configure MySQL connection details
url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password=getpass("Enter MySQL password: "),
    host="127.0.0.1",
    port=3306,
    database="amazon_india_analytics"
)

# Create database connection engine
engine = create_engine(url)

# Test MySQL connection
with engine.connect() as connection:
    connection.execute(text("SELECT 1"))
    print("MySQL Connected Successfully!")


# Insert cleaned data into MySQL if the table is empty
with engine.begin() as connection:
    count = connection.execute(
        text("SELECT COUNT(*) FROM fact_sales")
    ).scalar()

    if count == 0:
        df.to_sql(
            name="fact_sales",
            con=connection,
            if_exists="append",
            index=False,
            chunksize=1000
        )
        print("Data Inserted Successfully!")
    else:
        print("Table already contains data. Import skipped.")