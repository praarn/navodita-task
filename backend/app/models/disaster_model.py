from sqlalchemy import Column, Integer, String, Float

from app.database.db import Base


class Disaster(Base):

    __tablename__ = "disasters"

    id = Column(Integer, primary_key=True, index=True)

    type = Column(String)

    city = Column(String)

    risk = Column(String)

    confidence = Column(String)

    status = Column(String)

    lat = Column(Float)

    lng = Column(Float)