from sqlalchemy import text
from db.database import engine
import pandas as pd


def get_connection():
    return engine.connect()


# 1. Top strongest earthquakes
def top_earthquakes(limit=10):
    query = f"""
    SELECT *
    FROM earthquakes
    ORDER BY magnitude DESC
    LIMIT {limit};
    """

    with get_connection() as conn:
        df = pd.read_sql(text(query), conn)

    return df


# 2. Earthquake count by severity
def severity_distribution():
    query = """
    SELECT severity, COUNT(*) as count
    FROM earthquakes
    GROUP BY severity
    ORDER BY count DESC;
    """

    with get_connection() as conn:
        df = pd.read_sql(text(query), conn)

    return df


# 3. Average magnitude
def average_magnitude():
    query = """
    SELECT AVG(magnitude) as avg_magnitude
    FROM earthquakes;
    """

    with get_connection() as conn:
        result = conn.execute(text(query)).fetchone()

    return result[0]


# Run test
if __name__ == "__main__":
    print("\nTOP EARTHQUAKES")
    print(top_earthquakes())

    print("\nSEVERITY DISTRIBUTION")
    print(severity_distribution())

    print("\nAVERAGE MAGNITUDE")
    print(average_magnitude())