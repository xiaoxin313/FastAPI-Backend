from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import datetime

class DeveloperCreate(BaseModel):
  name: str
  email: str
  country: str
  upwork_profile_url: str
  github_profile_url: Optional[str] = None
  stackoverflow_profile_url: Optional[str] = None
  personal_portfolio_url: Optional[str] = None

  @field_validator('github_profile_url', 'stackoverflow_profile_url', 'personal_portfolio_url')
  def validate_url(cls, value):
    if(value):
      if not(value.startswith('https://')):
        raise ValueError("URL must start with https://")
    return value
  
  def validate_at_least_one_url(cls, value):
    links = [value['github_profile_url'], value['stackoverflow_profile_url'], value['personal_portfolio_url']]
    if(not any(links)):
      raise ValueError("At least one URL is required")
    return value

class DeveloperResponse(BaseModel):
  id: int
  name: str
  email: str
  country: str
  upwork_profile_url: str
  github_profile_url: Optional[str] = None
  stackoverflow_profile_url: Optional[str] = None
  personal_portfolio_url: Optional[str] = None
  email_sent: bool
  email_sent_at: Optional[datetime] = None
  created_at: datetime
  updated_at: datetime

  class Config:
    from_attributes = True