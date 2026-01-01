from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class UserSignup(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class PaperCreate(BaseModel):
    title: str
    filename: str
    file_path: str
    file_size: Optional[int] = None

class HighlightCreate(BaseModel):
    paper_id: str
    content: str
    page_number: Optional[int] = None
    position_data: Optional[dict] = None
    tags: Optional[List[str]] = []
    note: Optional[str] = None
