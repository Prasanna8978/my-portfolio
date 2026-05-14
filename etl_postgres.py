# ================================
# Full ETL Pipeline
# CSV → Python → PostgreSQL
# ================================
import pandas as pd
import psycopg2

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
    df["salary"]     = df["salary"].fillna(df["salary"].mean())
    df["age"]        = df["age"].fillna(df["age"].mean())

    # Fix impossible age
    avg_age  = df["age"].mean()
    df["age"] = df["age"].apply(lambda x: avg_age if x > 100 else x)

    # Round numbers
    df["salary"] = df["salary"].round(2)
    df["age"]    = df["age"].round(0).astype(int)

    print("✅ Transformed", len(df), "rows")
    return df

# ---- LOAD ----
def load(df):
    print("\n📤 Loading data to PostgreSQL...")

    # Connect to PostgreSQL
    conn = psycopg2.connect(
        host     = "localhost",
        database = "portfolio",
        user     = "prasanna"
    )
    cursor = conn.cursor()

    # Create table if not exists
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS etl_employees (
            id         SERIAL PRIMARY KEY,
            name       VARCHAR(100),
            age        INTEGER,
            city       VARCHAR(100),
            salary     NUMERIC,
            department VARCHAR(100)
        )
    """)

    # Clear old data
    cursor.execute("DELETE FROM etl_employees")

    # Insert each row
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO etl_employees
            (name, age, city, salary, department)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            row["name"],
            row["age"],
            row["city"],
            row["salary"],
            row["department"]
        ))

    # Save changes
    conn.commit()

    print("✅ Loaded", len(df), "rows to PostgreSQL!")

    # Verify data
    cursor.execute("SELECT * FROM etl_employees")
    rows = cursor.fetchall()
    print("\n--- Data in PostgreSQL ---")
    for row in rows:
        print(row)

    cursor.close()
    conn.close()

# ---- RUN PIPELINE ----
def run_pipeline():
    print("🚀 Starting ETL Pipeline...")
    print("=" * 40)

    df = extract("messy-data.csv")
    df = transform(df)
    load(df)

    print("=" * 40)
    print("🎉 ETL Pipeline completed!")

# Run it!
run_pipeline()