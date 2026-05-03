from datetime import datetime
from pydantic import BaseModel


class ContentModuleBase(BaseModel):
    title: str
    slug: str
    tier_required: str
    content_markdown: str


class ContentModuleResponse(BaseModel):
    id: int
    title: str
    slug: str
    tier_required: str
    created_at: datetime

    class Config:
        from_attributes = True


class ContentModuleDetail(ContentModuleResponse):
    content_markdown: str

    class Config:
        from_attributes = True
