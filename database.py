

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-4611a9fe06f24265be41d34f39750c9b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzA3ODYyODAsInAiOnsicm9hIjp7Im5zIjpbIjAzMDJhNDY1LWM3NzktNDYyMC1iM2E1LTFiY2FlYjFiZTljMyJdfSwicnciOnsibnMiOlsiMDMwMmE0NjUtYzc3OS00NjIwLWIzYTUtMWJjYWViMWJlOWMzIl19fSwicmlkIjoiMzlkNjlkZjctMjA5MS00MzI2LThhYTYtZmMzYmFlMWRmNDVkIn0.SpDkO7m2RyiQor8Pwvxo72NGSjHav6m4zVP65-2LlVpZATVya4ek2cNJ6mwDgSFAkZ20wryHz7KTX5E79oczCQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

