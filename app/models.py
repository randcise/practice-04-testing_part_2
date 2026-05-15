from sqlalchemy import Column, Integer, String, Text

from app.database import Base


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    content = Column(Text, nullable=False)

    tags = Column(String, nullable=False)

    status = Column(String, nullable=False)

    owner_id = Column(Integer, nullable=False)
