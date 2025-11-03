# BuildBazaar Backend (Django + DRF)

## Quickstart
```bash
python -m venv .venv && . .venv/Scripts/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Environment
cp .env.example .env  # or copy manually on Windows

# DB & fixtures
python manage.py migrate
python manage.py loaddata fixtures/categories.json fixtures/brands.json fixtures/products.json

# Run
python manage.py runserver 0.0.0.0:8000
```

## Auth (JWT)
- `POST /api/auth/signup/`  {username, email, password}
- `POST /api/auth/login/`   {username, password} -> access, refresh
- `POST /api/auth/refresh/` {refresh}
- `GET  /api/auth/me/`      (Authorization: Bearer <access>)

## Catalog
- `GET /api/categories/`
- `GET /api/products/?search=cement&ordering=price`
- `GET /api/services/`
- `GET /api/professionals/`

## Orders (requires JWT)
- `GET/POST /api/orders/`

## Contact
- `GET/POST /api/contacts/`


## New endpoints (v2)
- Vendors: `GET/POST /api/vendors/`
- Professionals: `GET/POST /api/professionals/` (+ portfolio `/api/portfolio/`, reviews `/api/pro-reviews/`)
- Service Bookings: `GET/POST /api/bookings/`
- Wishlist (JWT): `GET/POST /api/wishlist/`
- Newsletter: `POST /api/newsletter/`
- Dashboards (JWT):
  - Customer: `GET /api/dashboard/customer/`
  - Professional: `GET /api/dashboard/professional/`

## Extra fixtures
```bash
python manage.py loaddata fixtures/vendors.json fixtures/professionals.json fixtures/portfolio.json fixtures/pro_reviews.json
```


## New endpoints (v3)
- `GET /api/services/trending/`
- `GET /api/search/?q=cement&type=all|products|services|vendors`
- `GET /api/stats/`
- `GET /api/testimonials/`
- `GET /api/dashboard/vendor/`

### Seed Services
```bash
python manage.py loaddata fixtures/services.json
```
