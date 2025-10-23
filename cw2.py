from sqlalchemy import create_engine
from sqlalchemy import Integer, String, Boolean, DateTime, Float, select, update, delete
from sqlalchemy.orm import declarative_base, Mapped, mapped_column, Session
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

with Session(engine) as session:
    session.add_all([
        Experiment(
            title="Test Experiment 1",
            created_at=datetime.now(),
            type=1,
            finished=False
        ),
        Experiment(
            title="Test Experiment 2",
            created_at=datetime.now(),
            type=2,
            finished=True,
            id=5
        ),
        Experiment(
            title="Test Experiment 3",
            created_at=datetime.now(),
            type=1,
            finished=False,
            # if we skip id here, it will auto-increment from the last highest id (will be 6)
        )
    ])
    session.commit()

# CREATE
with Session(engine) as session:
    payloads = [
        {
            "id": i,
            "real_value": float(i * 2),
            "target_value": float(i * 2.1)
        } for i in range(1, 11)
    ]
    session.add_all([
        DataPoint(**payload) for payload in payloads
    ])
    session.commit()

# READ
with Session(engine) as session:
    experiments = session.scalars(select(Experiment)).all()
    data_points = session.scalars(select(DataPoint)).all()

    print("Experiments:", [experiment.title for experiment in experiments])
    print("Data Points:", [datapoint.id for datapoint in data_points])


# UPDATE
with Session(engine) as session:
    statement = update(Experiment).where(
        Experiment.finished != True).values(finished=True)
    session.execute(statement)
    session.commit()

# DELETE
with Session(engine) as session:
    statement = delete(Experiment)
    statement2 = delete(DataPoint)
    session.execute(statement)
    session.execute(statement2)
    session.commit()
