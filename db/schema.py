from sqlalchemy import Table, Column, Integer, Float, String, DateTime, MetaData

metadata = MetaData()

earthquakes = Table(
    "earthquakes",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("event_id", String),
    Column("time", DateTime),
    Column("magnitude", Float),
    Column("place", String),
    Column("latitude", Float),
    Column("longitude", Float),
    Column("depth", Float),
    Column("severity", String),
)