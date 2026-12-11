"""
Create a table in the database using SQLAlchemy ORM.

TABLE Item

python ch6/02_create_table.py
"""
import os
from datetime import datetime
from decimal import Decimal

from dotenv import load_dotenv
from sqlalchemy import create_engine, Integer, String, Numeric, DateTime, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

class Base(DeclarativeBase):
    pass

class Item(Base):
    __tablename__ = "item"

    # id = Column(Integer, primary_key=True)    # old style alchemy 1.x
    id: Mapped[int] = mapped_column(Integer, primary_key=True)  # new style alchemy 2.x

    name: Mapped[str] = mapped_column(String(100), index=True)

    description: Mapped[str] = mapped_column(String(500))

    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    # updated_at: Mapped[datetime] = mapped_column(
    #     DateTime(timezone=True),
    #     server_default=func.now(),
    #     onupdate=func.now()
    # )

Base.metadata.create_all(engine)
print("Table 'items' created successfully.")