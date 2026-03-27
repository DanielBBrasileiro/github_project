from sqlalchemy.orm import Relationship
from sqlalchemy import Column, Intenger, String, ForeignKey
from sqlalchemy.orm import relationship
from infra.config.base import Base

class Developers(Base):
    __tablename__ = 'Developers'

    id = Column(Intenger,primary_key=True,autoincrement=True)
    login = Column(String(50), nullable=False)
    name = Column(String(100),nullable=False)
    repo_quantities = Column(Intenger)

    repositories = Relationship('Repositories',backref='Developer',lazy='subquerie')


class Repositories(Base):
    __tablename__ = 'Repositories'

    id = Column(Intenger, primary_key=True,autoincrement=True)
    repository_name = Column(String(100),nullable=False)
    main_language = Column(String(30),nullable=False)
    developer_id = Column(Intenger,ForeignKey(Developers.id))