from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Enum
import enum

from app.core.database import Base


class Tier(str, enum.Enum):
    BLUEPRINT = "blueprint"
    BUILDER = "builder"
    ARCHITECT = "architect"


class UserStatus(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    CANCELLED = "cancelled"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    stripe_customer_id = Column(String(255), unique=True, nullable=True)
    tier = Column(Enum(Tier), default=Tier.BLUEPRINT, nullable=False)
    status = Column(Enum(UserStatus), default=UserStatus.ACTIVE, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
