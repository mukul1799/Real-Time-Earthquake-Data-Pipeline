from sqlalchemy import insert
from db.database import engine
from db.schema import earthquakes
from ingestion.fetch_data import fetch_earthquake_data
from etl.process_data import clean_earthquake_data

import logging

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO
)

logging.info("ETL Started")

logging.info("Data Loaded Successfully")

def load_data():
    # Step 1: Extract
    raw_df = fetch_earthquake_data()

    # Step 2: Transform
    clean_df = clean_earthquake_data(raw_df)

    # Step 3: Convert DataFrame to dict records
    records = clean_df.to_dict(orient="records")

    # Step 4: Insert into PostgreSQL
    with engine.begin() as conn:
        conn.execute(insert(earthquakes), records)

    print(f"Loaded {len(records)} records into PostgreSQL successfully!")


if __name__ == "__main__":
    load_data()