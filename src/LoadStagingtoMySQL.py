from sqlalchemy import create_engine
import pandas as pd

df = pd.read_csv("data/clean/fifa21_clean.csv")


engine = create_engine(
    "mysql+pymysql://root@localhost:3308/dataset_fifa_21"
)
from sqlalchemy import text

with engine.connect() as conn:
    conn.execute(text("SELECT 1"))

df.to_sql(
    name="fifa21_clean",
    con=engine,
    if_exists="replace",
    index=False
)

