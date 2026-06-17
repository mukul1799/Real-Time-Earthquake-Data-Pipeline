import pandas as pd


def clean_earthquake_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    ETL Step: Clean and transform raw earthquake data
    """

    # 1. Remove missing values
    df = df.dropna()

    # 2. Convert magnitude to numeric (safe)
    df["magnitude"] = pd.to_numeric(df["magnitude"], errors="coerce")

    # 3. Filter invalid magnitudes
    df = df[df["magnitude"] >= 0]

    # 4. Sort by time (latest first)
    df = df.sort_values(by="time", ascending=False)

    # 5. Reset index
    df = df.reset_index(drop=True)

    # 6. Feature engineering: severity category
    def categorize(mag):
        if mag < 2.5:
            return "Minor"
        elif mag < 5.0:
            return "Light"
        elif mag < 7.0:
            return "Moderate"
        else:
            return "Strong"

    df["severity"] = df["magnitude"].apply(categorize)

    # 7. Remove duplicate earthquakes
    df = df.drop_duplicates(subset=["event_id"])

    # 8. Remove missing coordinates
    df = df.dropna(
    subset=["latitude", "longitude"]
    )

    # 9. Remove invalid magnitudes
    df = df[
    df["magnitude"] >= 0
    ]

    return df

if __name__ == "__main__":
    # test ETL independently
    from ingestion.fetch_data import fetch_earthquake_data

    raw_df = fetch_earthquake_data()
    clean_df = clean_earthquake_data(raw_df)

    print("\nRAW DATA:")
    print(raw_df.head())

    print("\nCLEANED DATA:")
    print(clean_df.head())

    print(f"\nRows before: {len(raw_df)}")
    print(f"Rows after: {len(clean_df)}")