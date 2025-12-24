

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-1aedaf45ea60454ebbbb49264d749ac5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1OTYyOTAsInAiOnsicm9hIjp7Im5zIjpbIjM1NWMxYzYwLWI4MmYtNGYwNi1iMWY1LWUxOTAzNzk1M2U2ZiJdfSwicnciOnsibnMiOlsiMzU1YzFjNjAtYjgyZi00ZjA2LWIxZjUtZTE5MDM3OTUzZTZmIl19fSwicmlkIjoiZDRiYzI0YzQtZWZkNy00NmRlLTg4ZjMtYjZjNTVhZDRlMTdkIn0.mynSO-GbL_faxF4fjS1ewZsLyYgwYJeWiwT8icRDdic-zdcWNFC1XCz9bnGrxijw6PYEPp_Pv_lSdQpEGx4_BQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

