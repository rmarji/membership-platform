#!/usr/bin/env python3
"""
Backend API Test Suite for Membership Platform
Tests: auth, content access control, checkout flow, tier logic
"""

import unittest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.core.database import Base, get_db
from app.models.user import User, Tier
from app.models.content import ContentModule, TierLevel
from app.core.security import get_password_hash

# Setup test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


class TestHealthEndpoints(unittest.TestCase):
    """Test health check endpoints."""

    def test_root_health(self):
        """Root health endpoint returns healthy."""
        response = client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "healthy")

    def test_api_health(self):
        """API health endpoint returns service info."""
        response = client.get("/api/v1/health")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "healthy")
        self.assertIn("service", data)


class TestContentAccessControl(unittest.TestCase):
    """Test tier-based content access control."""

    @classmethod
    def setUpClass(cls):
        Base.metadata.create_all(bind=engine)
        db = TestingSessionLocal()
        
        # Seed test content modules
        modules = [
            ContentModule(
                slug="blueprint-module",
                title="Blueprint Content",
                tier_required=TierLevel.BLUEPRINT,
                content_markdown="# Blueprint\n\nFree content"
            ),
            ContentModule(
                slug="builder-module",
                title="Builder Content",
                tier_required=TierLevel.BUILDER,
                content_markdown="# Builder\n\nPremium content"
            ),
            ContentModule(
                slug="architect-module",
                title="Architect Content",
                tier_required=TierLevel.ARCHITECT,
                content_markdown="# Architect\n\nEnterprise content"
            ),
        ]
        for m in modules:
            db.add(m)
        db.commit()
        db.close()

    @classmethod
    def tearDownClass(cls):
        Base.metadata.drop_all(bind=engine)

    def test_list_content_anonymous(self):
        """Anonymous users see only BLUEPRINT content."""
        response = client.get("/api/v1/content/")
        self.assertEqual(response.status_code, 200)
        modules = response.json()
        # Should only see blueprint tier (lowercase string value)
        self.assertTrue(all(m["tier_required"] == "blueprint" for m in modules), 
                       f"Expected all blueprint, got: {[m['tier_required'] for m in modules]}")

    def test_get_blueprint_content_anonymous(self):
        """Anonymous users can access BLUEPRINT content."""
        response = client.get("/api/v1/content/blueprint-module")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["slug"], "blueprint-module")

    def test_get_builder_content_anonymous_fails(self):
        """Anonymous users cannot access BUILDER content."""
        response = client.get("/api/v1/content/builder-module")
        self.assertEqual(response.status_code, 401)

    def test_get_architect_content_anonymous_fails(self):
        """Anonymous users cannot access ARCHITECT content."""
        response = client.get("/api/v1/content/architect-module")
        self.assertEqual(response.status_code, 401)

    def test_get_nonexistent_module(self):
        """Non-existent module returns 404."""
        response = client.get("/api/v1/content/does-not-exist")
        self.assertEqual(response.status_code, 404)


class TestAuthFlow(unittest.TestCase):
    """Test authentication endpoints."""

    @classmethod
    def setUpClass(cls):
        Base.metadata.create_all(bind=engine)

    def setUp(self):
        # Clear users before each test
        db = TestingSessionLocal()
        db.query(User).delete()
        db.commit()
        db.close()

    @classmethod
    def tearDownClass(cls):
        Base.metadata.drop_all(bind=engine)

    def test_register_new_user(self):
        """Can register a new user."""
        response = client.post(
            "/api/v1/auth/register",
            json={"email": "test@example.com", "password": "testpassword123"}
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["email"], "test@example.com")
        self.assertEqual(data["tier"], "blueprint")
        self.assertIn("id", data)

    def test_register_duplicate_email_fails(self):
        """Cannot register with duplicate email."""
        # First registration
        client.post(
            "/api/v1/auth/register",
            json={"email": "duplicate@example.com", "password": "testpassword123"}
        )
        # Second should fail
        response = client.post(
            "/api/v1/auth/register",
            json={"email": "duplicate@example.com", "password": "differentpassword"}
        )
        self.assertEqual(response.status_code, 400)

    def test_login_with_valid_credentials(self):
        """Can login with valid credentials."""
        # Register first
        client.post(
            "/api/v1/auth/register",
            json={"email": "login@example.com", "password": "mypassword123"}
        )
        # Login
        response = client.post(
            "/api/v1/auth/login",
            data={"username": "login@example.com", "password": "mypassword123"}
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("access_token", data)

    def test_login_with_invalid_credentials(self):
        """Login with invalid credentials fails."""
        response = client.post(
            "/api/v1/auth/login",
            data={"username": "nobody@example.com", "password": "wrongpassword"}
        )
        self.assertEqual(response.status_code, 401)


class TestTierLogic(unittest.TestCase):
    """Test tier comparison logic directly."""

    def test_tier_order(self):
        """Tier ordering is correct: BLUEPRINT < BUILDER < ARCHITECT."""
        from app.api.v1.content import tier_has_access
        
        # BLUEPRINT can access BLUEPRINT
        self.assertTrue(tier_has_access(Tier.BLUEPRINT, TierLevel.BLUEPRINT))
        
        # BLUEPRINT cannot access BUILDER
        self.assertFalse(tier_has_access(Tier.BLUEPRINT, TierLevel.BUILDER))
        
        # BUILDER can access BLUEPRINT and BUILDER
        self.assertTrue(tier_has_access(Tier.BUILDER, TierLevel.BLUEPRINT))
        self.assertTrue(tier_has_access(Tier.BUILDER, TierLevel.BUILDER))
        
        # BUILDER cannot access ARCHITECT
        self.assertFalse(tier_has_access(Tier.BUILDER, TierLevel.ARCHITECT))
        
        # ARCHITECT can access all
        self.assertTrue(tier_has_access(Tier.ARCHITECT, TierLevel.BLUEPRINT))
        self.assertTrue(tier_has_access(Tier.ARCHITECT, TierLevel.BUILDER))
        self.assertTrue(tier_has_access(Tier.ARCHITECT, TierLevel.ARCHITECT))


class TestStripeConfig(unittest.TestCase):
    """Test Stripe configuration endpoint."""

    def test_get_stripe_config(self):
        """Stripe config returns publishable key and prices."""
        response = client.get("/api/v1/checkout/config")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("publishable_key", data)
        self.assertIn("prices", data)
        self.assertIn("blueprint", data["prices"])
        self.assertIn("builder", data["prices"])
        self.assertIn("architect", data["prices"])


class TestCheckoutValidation(unittest.TestCase):
    """Test checkout request validation."""

    @classmethod
    def setUpClass(cls):
        Base.metadata.create_all(bind=engine)

    def setUp(self):
        db = TestingSessionLocal()
        db.query(User).delete()
        db.commit()
        db.close()

    @classmethod
    def tearDownClass(cls):
        Base.metadata.drop_all(bind=engine)

    def test_checkout_requires_password_for_new_user(self):
        """Checkout requires password for new users."""
        # Note: This will fail with Stripe error but validates the user creation logic
        # Without actual Stripe keys, we can't fully test but can validate schema
        response = client.post(
            "/api/v1/checkout/create-session",
            json={"price_id": "price_test_blueprint", "email": "newuser@example.com"}
        )
        # Should fail with 400 (password required) not 500
        self.assertEqual(response.status_code, 400)
        
    def test_checkout_accepts_existing_user(self):
        """Checkout accepts existing user without password."""
        # Register user first
        client.post(
            "/api/v1/auth/register",
            json={"email": "existing@example.com", "password": "testpassword123"}
        )
        # Now checkout should work (returns dummy URL without real Stripe)
        response = client.post(
            "/api/v1/checkout/create-session",
            json={"price_id": "price_test_blueprint", "email": "existing@example.com"}
        )
        # With mock/no Stripe key, returns dummy session
        self.assertEqual(response.status_code, 200)
        self.assertIn("session_url", response.json())


def run_tests():
    """Run all tests and return summary."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestHealthEndpoints))
    suite.addTests(loader.loadTestsFromTestCase(TestContentAccessControl))
    suite.addTests(loader.loadTestsFromTestCase(TestAuthFlow))
    suite.addTests(loader.loadTestsFromTestCase(TestTierLogic))
    suite.addTests(loader.loadTestsFromTestCase(TestStripeConfig))
    suite.addTests(loader.loadTestsFromTestCase(TestCheckoutValidation))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)
