import logging
from db.load_data import load_data

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_pipeline():
    print("=" * 60)
    print("🌍 REAL-TIME EARTHQUAKE DATA PIPELINE")
    print("=" * 60)

    try:
        print("\n📥 Extracting earthquake data from USGS API...")
        print("🔄 Processing and transforming data...")
        print("💾 Loading records into PostgreSQL...\n")

        load_data()

        print("\n✅ Pipeline completed successfully!")
        print("📊 Data is now available in PostgreSQL")
        print("📈 Dashboard ready for visualization")

    except Exception as e:
        print(f"\n❌ Pipeline failed: {e}")
        logging.error(f"Pipeline failed: {e}")

if __name__ == "__main__":
    run_pipeline()