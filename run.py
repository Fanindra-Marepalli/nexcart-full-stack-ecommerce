"""Single-command local launcher for NEXCART."""

from app import app

if __name__ == "__main__":
    print("=" * 60)
    print("  NEXCART Full-Stack E-Commerce Platform")
    print("  Open: http://127.0.0.1:5050")
    print("  Demo Accounts:")
    print("    Customer : customer@nexcart.com / Customer@123")
    print("    Seller   : seller@nexcart.com   / Seller@123")
    print("    Admin    : admin@nexcart.com    / Admin@123")
    print("=" * 60)
    app.run(debug=True, host="127.0.0.1", port=5050)
