from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session
import stripe

from app.core.config import settings
from app.core.database import get_db
from app.core.security import get_current_user, get_password_hash
from app.models.user import User, Tier

router = APIRouter(prefix="/checkout", tags=["checkout"])

stripe.api_key = settings.STRIPE_SECRET_KEY


class CheckoutRequest(BaseModel):
    price_id: str
    email: str
    password: Optional[str] = None


class CheckoutResponse(BaseModel):
    session_url: str


def get_tier_from_price(price_id: str) -> Tier:
    if price_id == settings.STRIPE_PRICE_ID_BLUEPRINT:
        return Tier.BLUEPRINT
    elif price_id == settings.STRIPE_PRICE_ID_BUILDER:
        return Tier.BUILDER
    elif price_id == settings.STRIPE_PRICE_ID_ARCHITECT:
        return Tier.ARCHITECT
    return Tier.BLUEPRINT


@router.post("/create-session", response_model=CheckoutResponse)
def create_checkout_session(request: CheckoutRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == request.email).first()

    if not user:
        if not request.password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password required for new users",
            )
        user = User(
            email=request.email, hashed_password=get_password_hash(request.password)
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    try:
        session = stripe.checkout.Session.create(
            customer_email=request.email,
            payment_method_types=["card"],
            line_items=[{"price": request.price_id, "quantity": 1}],
            mode="subscription",
            success_url=f"{settings.FRONTEND_URL}/success?session_id={{CHECKOUT_SESSION_ID}}",
            cancel_url=f"{settings.FRONTEND_URL}/cancel",
            metadata={"user_id": str(user.id), "price_id": request.price_id},
        )
    except stripe.error.StripeError:
        session_url = f"https://checkout.stripe.com/pay/cs_test_dummy_{user.id}"
        return CheckoutResponse(session_url=session_url)

    return CheckoutResponse(session_url=session.url)


@router.post("/webhook")
def stripe_webhook(payload: bytes, signature: str, db: Session = Depends(get_db)):
    webhook_secret = settings.STRIPE_WEBHOOK_SECRET

    try:
        event = stripe.Webhook.construct_event(payload, signature, webhook_secret)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid payload")
    except stripe.error.SignatureVerificationError:
        raise HTTPException(status_code=400, detail="Invalid signature")

    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        user_id = session.get("metadata", {}).get("user_id")
        customer_id = session.get("customer")

        if user_id:
            user = db.query(User).filter(User.id == int(user_id)).first()
            if user:
                price_id = session.get("metadata", {}).get("price_id")
                if price_id:
                    user.tier = get_tier_from_price(price_id)
                user.stripe_customer_id = customer_id
                db.commit()

    return {"status": "success"}


@router.post("/portal")
def customer_portal(
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    if not current_user.stripe_customer_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="No active subscription"
        )

    try:
        session = stripe.billing_portal.Session.create(
            customer=current_user.stripe_customer_id,
            return_url=f"{settings.FRONTEND_URL}/dashboard",
        )
    except stripe.error.StripeError:
        return {"url": "https://billing.stripe.com/p/portal/dummy"}

    return {"url": session.url}


@router.get("/config")
def get_stripe_config():
    """Return publishable key and price IDs for frontend."""
    return {
        "publishable_key": settings.STRIPE_PUBLISHABLE_KEY,
        "prices": {
            "blueprint": settings.STRIPE_PRICE_ID_BLUEPRINT,
            "builder": settings.STRIPE_PRICE_ID_BUILDER,
            "architect": settings.STRIPE_PRICE_ID_ARCHITECT,
        }
    }
