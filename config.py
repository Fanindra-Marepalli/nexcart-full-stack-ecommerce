"""Configuration for the NEXCART full-stack e-commerce platform."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    SECRET_KEY = os.environ.get("NEXCART_SECRET_KEY", "nexcart-dev-secret-change-in-production-9f8e7d6c")
    DATABASE_PATH = Path(os.environ.get("NEXCART_DB_PATH", str(BASE_DIR / "database" / "nexcart.db")))
    UPLOAD_FOLDER = BASE_DIR / "static" / "images" / "uploads"
    ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}
    MAX_CONTENT_LENGTH = 6 * 1024 * 1024  # 6 MB max upload

    # Session security
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    PERMANENT_SESSION_LIFETIME = 60 * 60 * 24 * 7  # 7 days

    # Business rules (authoritative server-side constants)
    FREE_SHIPPING_THRESHOLD = 999.0
    STANDARD_SHIPPING_FEE = 79.0
    EXPRESS_SHIPPING_FEE = 149.0
    PLATFORM_COMMISSION_RATE = 0.08  # 8% marketplace fee on seller sales
    TAX_RATE = 0.0  # Prices displayed tax-inclusive (standard INR retail UX)
    CURRENCY_SYMBOL = "₹"

    # Order status workflow
    ORDER_STATUSES = [
        "Order Placed",
        "Confirmed",
        "Processing",
        "Packed",
        "Shipped",
        "Out for Delivery",
        "Delivered",
        "Cancelled",
        "Return Requested",
        "Returned",
    ]
    CANCELLABLE_STATUSES = {"Order Placed", "Confirmed", "Processing", "Packed"}
    RETURNABLE_STATUSES = {"Delivered"}
    SELLER_UPDATABLE_STATUSES = {"Confirmed", "Processing", "Packed", "Shipped"}

    # Demo payment settings
    PAYMENT_MODE = "demo"  # Always clearly labeled as test/demo mode

    @classmethod
    def ensure_directories(cls) -> None:
        cls.DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
        cls.UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)
        (BASE_DIR / "static" / "images" / "hero").mkdir(parents=True, exist_ok=True)
        (BASE_DIR / "static" / "images" / "products").mkdir(parents=True, exist_ok=True)
