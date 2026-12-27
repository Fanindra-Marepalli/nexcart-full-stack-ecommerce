# NEXCART — Full-Stack E-Commerce Platform

NEXCART is a commercial-style full-stack e-commerce web application built with **Python Flask, SQLite, Jinja2, HTML5, CSS3, and Vanilla JavaScript**.

It is stored as a separate project on the Desktop:

`C:\Users\LENOVO\Desktop\nexcart`

This keeps the existing Counterfeit Medicine Detection project separate and untouched.

## Quick Start

Open PowerShell or the VS Code terminal and run:

```powershell
cd C:\Users\LENOVO\Desktop\nexcart
..\Counterfeit-Medicine-Detection\venv\Scripts\python.exe run.py
```

Then open **http://127.0.0.1:5050** in your browser.

Keep the terminal open while using the website. Press `Ctrl+C` in the terminal to stop the server.

The SQLite database (`database\nexcart.db`) is automatically created and seeded on first startup with 10 categories, 30 products with variants, coupons, verified reviews, sample orders, notifications, and demo accounts.

## Demo Accounts

| Role | Email | Password |
|---|---|---|
| Customer | customer@nexcart.com | Customer@123 |
| Seller | seller@nexcart.com | Seller@123 |
| Admin | admin@nexcart.com | Admin@123 |

Active promo codes: `WELCOME15`, `NEXSAVE10`, `FLAT500`, `FREESHIP`.

## Key Features Implemented

- **Customer Storefront:** Responsive hero banner, announcement bar, search autocomplete, search history, PIN code delivery checker, dark/light mode, trending categories, deals, best sellers, featured brands, new arrivals, recently viewed products, testimonials, and newsletter subscription.
- **Catalog & Product Details:** Working filters for category, brand, price, rating, discount, color, size, and availability; sorting options; image gallery with zoom; variant selector; frequently bought together; related products; product comparison; and verified reviews.
- **Cart, Wishlist & Checkout:** Persistent database cart, guest cart merging after login, variant switching, coupon validation, server-side pricing, multi-step checkout, Cash on Delivery, and a local demo payment gateway supporting simulated success and failure/retry without duplicate orders.
- **Order Management:** Order tracking timeline, cancellation with stock restoration, return/replacement requests, reorder functionality, and printable HTML invoices.
- **Admin Dashboard:** KPI overview, revenue and category charts, product management, image uploads, categories, order workflow, return approvals, customer and seller management, inventory tracking, audit logs, coupons, review moderation, and analytics.
- **Seller Portal:** Seller registration, isolated product listings and inventory, order fulfillment updates, and sales, commission, and payout analytics.
- **Security:** Werkzeug PBKDF2-SHA256 password hashing, CSRF protection, HttpOnly/SameSite session cookies, role-based access control, seller isolation, server-side pricing, transactional stock deduction, parameterized SQLite queries, and login rate limiting.

## Local / Demo Limitations

- **Payments:** Razorpay Demo, UPI Demo, and Card Demo use the local NEXCART Demo Payment Gateway simulator. No real charges are made.
- **Email Notifications:** Order confirmations and alerts are stored locally in Account → Notifications & Email Log instead of being sent through external SMTP.
- **Database:** SQLite with WAL mode and foreign keys is used for local operation without requiring a separate database server.
- **Python Environment:** NEXCART uses the existing virtual environment located inside `Counterfeit-Medicine-Detection\venv`. This avoids installing additional packages. The two projects remain separate in their files and databases.

## Run Automated Tests

Open PowerShell or the VS Code terminal and run:

```powershell
cd C:\Users\LENOVO\Desktop\nexcart
..\Counterfeit-Medicine-Detection\venv\Scripts\pytest.exe tests\test_nexcart.py -v
```

