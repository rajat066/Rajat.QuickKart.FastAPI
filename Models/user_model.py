from sqlalchemy import Column, String, Integer, Date, CHAR
from Database import Base

class User(Base):
    __tablename__ = "Users"
    __table_args__ = {"schema":"dbo"}
    EmailId = Column(String(50), primary_key = True, nullable = False)
    UserPassword = Column(String(15), nullable = False)
    RoleId = Column(Integer, nullable = False)
    Gender = Column(CHAR(1), nullable = False)
    DateOfBirth = Column(Date, nullable = False)
    Address = Column(String(200), nullable = False)