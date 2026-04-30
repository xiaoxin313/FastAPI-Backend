from pydantic import BaseModel, ConfigDict, field_validator, model_validator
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

    @field_validator("upwork_profile_url", "github_profile_url", "stackoverflow_profile_url", "personal_portfolio_url")
    @classmethod
    def validate_url(cls, value: Optional[str]) -> Optional[str]:
        if value and not value.startswith("https://"):
            raise ValueError("URL must start with https://")
        return value

    @model_validator(mode="after")
    def validate_at_least_one_url(self):
        links = [self.github_profile_url, self.stackoverflow_profile_url, self.personal_portfolio_url]
        if not any(links):
            raise ValueError("At least one URL is required")
        return self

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

    model_config = ConfigDict(from_attributes=True)