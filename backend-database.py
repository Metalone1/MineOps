from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///data/mineops.db")
Session = sessionmaker(bind=engine)
session = Session()
