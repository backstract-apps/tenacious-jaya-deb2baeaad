

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-4c4ca964e62e475fab3b10659762c482-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMyMjUzNzYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkYzc3LWRkMDEtN2U4Zi1hZGJiLWQzNTY4YWNhNzkzOSJdfSwicnciOnsibnMiOlsiMDE5Y2RjNzctZGQwMS03ZThmLWFkYmItZDM1NjhhY2E3OTM5Il19fSwicmlkIjoiNGI0OTYxMjEtZDUyMi00NGM3LTgzOTItMzQ0ZWJjM2ZkMDBiIn0.mmb1BVUtvcDaIGzlh-J_SYW54TZl3ORp5B-pcc5zox5jbJpTHdBeY-J36th_F6xNs4fqPqAr1T6jlKACKYX7Bw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

