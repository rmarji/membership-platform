from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user_optional
from app.models.user import User, Tier
from app.models.content import ContentModule, TierLevel
from app.schemas.content import ContentModuleResponse, ContentModuleDetail

router = APIRouter(prefix="/content", tags=["content"])


def tier_has_access(user_tier: Tier, required_tier: TierLevel) -> bool:
    tier_order = [Tier.BLUEPRINT, Tier.BUILDER, Tier.ARCHITECT]
    required_order = [TierLevel.BLUEPRINT, TierLevel.BUILDER, TierLevel.ARCHITECT]

    user_index = tier_order.index(user_tier) if user_tier in tier_order else 0
    required_index = (
        required_order.index(required_tier) if required_tier in required_order else 0
    )

    return user_index >= required_index


@router.get("/", response_model=List[ContentModuleResponse])
def list_content(
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user_optional),
):
    modules = db.query(ContentModule).all()

    if current_user is None:
        return [m for m in modules if m.tier_required == TierLevel.BLUEPRINT]

    return modules


@router.get("/{slug}", response_model=ContentModuleDetail)
def get_content(
    slug: str,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_current_user_optional),
):
    module = db.query(ContentModule).filter(ContentModule.slug == slug).first()
    if not module:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Module not found"
        )

    if current_user is None:
        if module.tier_required != TierLevel.BLUEPRINT:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Login required to access this content",
            )
    else:
        if not tier_has_access(current_user.tier, module.tier_required):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"This content requires {module.tier_required.value} tier",
            )

    return module
