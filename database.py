

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-b5db1ab1d7ee483b8b10642839e64cd1-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzIxNzU5MTYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWM5ZGVhLTVkMDEtN2UwYi1iZjM2LTkxZDUyYjdlMWViOCJdfSwicnciOnsibnMiOlsiMDE5YzlkZWEtNWQwMS03ZTBiLWJmMzYtOTFkNTJiN2UxZWI4Il19fSwicmlkIjoiMTM3NWNhMGUtYWI0Ny00MzBkLWJlNjYtZjM3NzFiNzBjOTFmIn0.b7ZRy6F8TuAOexHmUTvXRv-_nMPxDHVwIaIn8buSlOP2Pdci3LWhI49Ykogr2YAycVx4HYVswp2MCBYMDSCADg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

