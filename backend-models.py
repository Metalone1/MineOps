from sqlalchemy import Column, Integer, String, Float, Date
from sqlalchemy.ext.declarative import declarative_base
from backend.database import engine

Base = declarative_base()

class Machine(Base):
    __tablename__ = "machines"
    id = Column(Integer, primary_key=True)
    nom = Column(String)
    etat = Column(String)
    conso_horaire = Column(Float)

class Client(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True)
    nom = Column(String)
    site = Column(String)

class Production(Base):
    __tablename__ = "production"
    id = Column(Integer, primary_key=True)
    date = Column(String)
    tonnage = Column(Float)
    machine_id = Column(Integer)
    client_id = Column(Integer)
    carburant = Column(Float)
    cout = Column(Float)

Base.metadata.create_all(engine)
