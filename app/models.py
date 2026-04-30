# Define the Developers modal using SQLAlchemy ORM

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime
from .database import Base

class Developer(Base):
  __tablename__ = "developers"

  id = Column(Integer, primary_key=True, index=True)
  name = Column(String, nullable=False)
  email = Column(String, nullable=False)
  country = Column(String, nullable=False)
  upwork_profile_url = Column(String, nullable=False)

  #recommend links
  github_profile_url = Column(String, nullable=True)
  stackoverflow_profile_url = Column(String, nullable=True)
  personal_portfolio_url = Column(String, nullable=True)

  #email track flags
  email_sent = Column(Boolean, default=False)
  email_sent_at = Column(DateTime, nullable=True)

  #metadata
  created_at = Column(DateTime, default=datetime.now)
  updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)