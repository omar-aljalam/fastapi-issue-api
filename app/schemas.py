from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional

class IssueStatus(str, Enum):
    open = "open"
    in_progress = "in_progress"
    closed = "closed"

class IssuePriotiry(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"

class IssueCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=5, max_length=1000)
    priority: IssuePriotiry = IssuePriotiry.medium

class IssueUpdate(BaseModel):
    title: Optional[str] = Field(default=None, max_digits=100)
    description: Optional[str] = Field(default=None, max_digits=1000)
    priority: Optional[IssuePriotiry] = None
    status: Optional[IssueStatus] = None

class IssueOut(BaseModel):
    id: str
    title: str
    description: str
    priority: IssuePriotiry
    status: IssueStatus