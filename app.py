"""Flask application factory for NEXCART."""

from __future__ import annotations

from flask import Flask, g, jsonify, render_template, request, session
from werkzeug.exceptions import HTTPException

from config import Config
from database.seed import seed_database
from routes.account import account_bp
from routes.admin import admin_bp
from routes.api import api_bp
from routes.auth import auth_bp
from routes.cart_checkout import cart_bp
from routes.seller import seller_bp
from routes.shop import shop_bp
from services.auth_service import get_csrf_token, load_current_user, validate_csrf
from services.cart_service import get_cart_count
from services.catalog_service import get_categories, get_wishlist_product_ids


def create_app(test_config: dict | None = None) -> Flask:
    Config.ensure_directories()
    app = Flask(__name__, template_folder="templates", static_folder="static")

    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)
        if "DATABASE_PATH" in test_config:
            Config.DATABASE_PATH = test_config["DATABASE_PATH"]

    seed_database()

    # Register blueprints
    app.register_blueprint(shop_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(account_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(seller_bp)

    @app.before_request
    def before_request():
        load_current_user()
        # CSRF enforcement for state-changing requests (skipping API testing only if disabled in test config)
        if request.method in ("POST", "PUT", "DELETE", "PATCH") and app.config.get("WTF_CSRF_ENABLED", True):
            if request.endpoint and request.endpoint != "static":
                if not validate_csrf():
                    if request.path.startswith("/api/"):
                        return jsonify({"ok": False, "message": "Invalid or missing CSRF token."}), 400
                    return render_template("errors/error.html", code=400, title="Invalid Session Token", message="Please refresh the page and try again."), 400

    @app.after_request
    def security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "SAMEORIGIN"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        return response

    @app.context_processor
    def inject_globals():
        user = getattr(g, "user", None)
        theme = session.get("theme") or (user.get("theme_preference") if user else "light") or "light"
        wl_count = len(get_wishlist_product_ids(user["id"])) if user else 0
        compare_count = len(session.get("compare_ids", []))
        return {
            "current_user": user,
            "csrf_token": get_csrf_token(),
            "nav_categories": get_categories(),
            "cart_count": get_cart_count(),
            "wishlist_count": wl_count,
            "compare_count": compare_count,
            "delivery_pincode": session.get("delivery_pincode", "560038"),
            "active_theme": theme,
            "currency": Config.CURRENCY_SYMBOL,
            "free_ship_threshold": Config.FREE_SHIPPING_THRESHOLD,
        }

    @app.template_filter("inr")
    def format_inr(value):
        try:
            num = float(value or 0)
            if num == int(num):
                return f"₹{int(num):,}"
            return f"₹{num:,.2f}"
        except Exception:
            return f"₹{value}"

    @app.errorhandler(403)
    def forbidden(e):
        return render_template("errors/error.html", code=403, title="Access Denied", message="You do not have permission to view this page."), 403

    @app.errorhandler(404)
    def not_found(e):
        return render_template("errors/error.html", code=404, title="Page Not Found", message="The page or product you're looking for doesn't exist."), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template("errors/error.html", code=500, title="Something Went Wrong", message="An unexpected error occurred. Please try again shortly."), 500

    @app.errorhandler(HTTPException)
    def handle_http(e):
        return render_template("errors/error.html", code=e.code or 500, title=e.name, message=e.description), e.code or 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5050)
