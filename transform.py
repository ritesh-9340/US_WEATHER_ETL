import sqlalchemy 
from sqlalchemy import select,Text
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy import Table, MetaData


from sqlalchemy import create_engine
from sqlalchemy.orm import Session,scoped_session
import os

class transform():

    def __init__(self):
        host = os.getenv("DB_HOST")
        port = os.getenv("DB_PORT")
        if not port:
            raise ValueError("DB_PORT is not set properly")
        db   = os.getenv("DB_NAME")
        user = os.getenv("DB_USER")
        pwd  = os.getenv("DB_PASSWORD")

         # Build SQLAlchemy URL (Postgres)
        self.db_url = f"postgresql+psycopg2://{user}:{pwd}@{host}:{port}/{db}"

         # Create engine once
        self.engine = create_engine(self.db_url, pool_pre_ping=True)
        self.metadata = MetaData()

        self.tables = {
            "weather_data": Table(
                "weather_data",
                self.metadata,
                autoload_with=self.engine
            )
        }

    def upsert_data(self, results):

        try:
            stmt = insert(self.tables["weather_data"]).values(results)

            stmt = stmt.on_conflict_do_update(
                index_elements=["id","city"],  
                set_={
                    "city": stmt.excluded.city,
                    "id": stmt.excluded.id,
                    "visibility": stmt.excluded.visibility,
                    "description": stmt.excluded.description,
                    "event_time": stmt.excluded.event_time
                }
            )

            with self.engine.begin() as conn:
                conn.execute(stmt)

        except Exception as err:
            print(f"Insert into weather_data failed: {err}")