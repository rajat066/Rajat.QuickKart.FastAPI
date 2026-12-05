from pydantic import BaseModel
from datetime import date
from typing import Optional

class UserProfileResponse(BaseModel):
    EmailId: str
    Gender: Optional[str] = None
    DateOfBirth: Optional[date] = None
    Address: Optional[str] = None