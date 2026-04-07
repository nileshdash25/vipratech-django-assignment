# VipraTech Store Assignment - Nilesh Dash

## Project Overview
This is a Django-based web application that demonstrates a seamless integration with Stripe Checkout. The goal was to create a functional store where users can select products, purchase them via Stripe, and view their order history without the risk of double-charging.

## Features
- **Product Catalog:** Interactive cards showing product details and prices.
- **Stripe Integration:** Secure payment processing using Stripe's hosted checkout.
- **Order History:** Real-time updates of successful orders on the dashboard.
- **Double-Charge Protection:** Logic implemented to prevent duplicate orders if a user refreshes the success page.

## Technical Assumptions
- The application uses a single-page architecture for ease of use.
- Authentication is not required for this demo; orders are tracked via session-based verification.
- Bootstrap 5 is used for styling to ensure responsiveness.

## Why Stripe Checkout?
I chose **Stripe Checkout** because it offloads the security burden of handling card data to Stripe. It is mobile-optimized and provides a conversion-tested UI, which fits the 48-hour development goal perfectly.

## How I Prevented Double-Charging
To ensure a consistent state:
1. Every Stripe Session ID is saved in the `Order` model with a `unique=True` constraint.
2. The `success` view verifies the payment status directly with Stripe's API before creating an order.
3. Using `get_or_create` ensures that if a user reloads the success URL, Django fetches the existing order instead of creating a new one.

## Setup Instructions
1. Clone the repo: `git clone https://github.com/nileshdash25/vipratech-django-assignment.git`
2. Create and activate venv: `python -m venv venv && source venv/bin/activate`
3. Install requirements: `pip install -r requirements.txt`
4. Set up `.env` with `STRIPE_PUBLIC_KEY` and `STRIPE_SECRET_KEY`.
5. Run migrations: `python manage.py migrate`
6. Start server: `python manage.py runserver`
