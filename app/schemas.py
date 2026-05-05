from pydantic import BaseModel, HttpUrl
from datetime import datetime


# request
class URLcreate(BaseModel):
    original_url: HttpUrl


# response
class URLResponse(BaseModel):
    id: int
    original_url: str
    short_code: str
    created_at: datetime
    click_count: int

    class Config:
        from_atttributes = True


# for click_count
class URLStats(BaseModel):
    short_Code: str
    original_url: str
    click_count: int
    created_at: datetime

    class Config:
        from_attributes = True
