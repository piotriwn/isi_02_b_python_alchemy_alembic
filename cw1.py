from sqlalchemy import create_engine
from sqlalchemy import Integer, String, Boolean, DateTime, Float
from sqlalchemy.orm import declarative_base, Mapped, mapped_column
from datetime import datetime

engine = create_engine("sqlite:///test.db", echo=True)
print(engine.connect())

Base = declarative_base()


class Experiment(Base):
    __tablename__ = 'experiments'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True))
    type: Mapped[int] = mapped_column(Integer)
    finished: Mapped[bool] = mapped_column(Boolean)


class DataPoint(Base):
    __tablename__ = 'data_points'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    real_value: Mapped[float] = mapped_column(Float)
    target_value: Mapped[float] = mapped_column(Float)


Base.metadata.create_all(engine)
