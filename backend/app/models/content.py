from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, Enum
import enum

from app.core.database import Base


class TierLevel(str, enum.Enum):
    BLUEPRINT = "blueprint"
    BUILDER = "builder"
    ARCHITECT = "architect"


class ContentModule(Base):
    __tablename__ = "content_modules"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    slug = Column(String(255), unique=True, index=True, nullable=False)
    tier_required = Column(Enum(TierLevel), default=TierLevel.BLUEPRINT, nullable=False)
    content_markdown = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
