# ================================
# My First ETL Pipeline!
# Extract → Transform → Load
# ================================
import pandas as pd

# ---- EXTRACT ----
def extract(filepath):
    print("📥 Extracting data from:", filepath)
    df = pd.read_csv(filepath)
    print("✅ Extracted", len(df), "rows")
    return df

# ---- TRANSFORM ----
def transform(df):
    print("\n🔄 Transforming data...")

    # Remove empty rows
    df = df.dropna(how="all")

    # Fix missing values
    df["name"]       = df["name"].fillna("Unknown")
    df["city"]       = df["city"].fillna("Unknown")
    df["department"] = df["department"].fillna("Unknown")

    # Fill missing numbers with average
    df["salary"] = df["salary"].fillna(df["salary"].mean())
    df["age"]    = df["age"].fillna(df["age"].mean())

    # Fix impossible age
    avg_age  = df["age"].mean()
    df["age"] = df["age"].apply(lambda x: avg_age if x > 100 else x)

    # Round salary to 2 decimals
    df["salary"] = df["salary"].round(2)
    df["age"]    = df["age"].round(0)

    print("✅ Transformed", len(df), "rows")
    print("✅ Missing values:", df.isnull().sum().sum())
    return df

# ---- LOAD ----
def load(df, filepath):
    print("\n📤 Loading data to:", filepath)
    df.to_csv(filepath, index=False)
    print("✅ Data saved successfully!")

# ---- RUN PIPELINE ----
def run_pipeline():
    print("🚀 Starting ETL Pipeline...")
    print("=" * 40)

    # Extract
    df = extract("messy-data.csv")

    # Transform
    df = transform(df)

    # Load
    load(df, "cleaned-data.csv")

    print("=" * 40)
    print("🎉 ETL Pipeline completed successfully!")
    print("Total rows processed:", len(df))

# Run it!
run_pipeline()