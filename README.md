# Business Listings Dashboard

A full-stack internship assignment starter/completion project using **React + FastAPI + MySQL**. It stores business listings, exposes bulk-insert and aggregate APIs, and visualizes city-, category-, and source-wise counts.

> **Sample data notice:** `database/sample_listings.csv` contains 500 synthetic demonstration records. They are not real businesses and must not be represented as scraped records. Replace them with data collected from a directory whose terms and robots rules permit your intended collection, or explain the permitted/mock-data approach in your demo.

## Features

- MySQL `listing_master` table with a uniqueness constraint to reduce duplicate listings.
- FastAPI bulk insert endpoint with Pydantic validation.
- Dashboard APIs for summary, city-wise, category-wise and source-wise counts.
- React dashboard with KPI cards, Recharts visualizations, refresh and search.
- CSV import utility and configurable scraper starter for permitted directory websites.
- CORS configuration and health endpoint.

## Project structure

```text
business-listings-dashboard/
├── backend/
│   ├── app/
│   │   ├── routers/          # listings and dashboard APIs
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models.py
│   │   └── schemas.py
│   ├── scripts/
│   │   ├── import_csv.py
│   │   └── scrape_directory.py
│   ├── .env.example
│   └── requirements.txt
├── database/
│   ├── schema.sql
│   └── sample_listings.csv
├── frontend/
│   ├── src/
│   ├── .env.example
│   └── package.json
└── README.md
```

## Prerequisites

- Python 3.10+
- Node.js 18+
- MySQL 8+
- Git (for submission)

## Setup on macOS

### 1. Create the database

Start MySQL, then from the project root run:

```bash
mysql -u root -p < database/schema.sql
```

Enter your MySQL password when prompted.

### 2. Configure and run the backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `backend/.env` and set your actual MySQL password in `DATABASE_URL`. Example:

```env
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/business_listings?charset=utf8mb4
CORS_ORIGINS=http://localhost:5173
```

Run the API:

```bash
uvicorn app.main:app --reload
```

Open API documentation at http://127.0.0.1:8000/docs and health at http://127.0.0.1:8000/health.

### 3. Load the included 500 demo records

Keep the backend running. Open another terminal from the project root:

```bash
cd backend
source .venv/bin/activate
python scripts/import_csv.py ../database/sample_listings.csv
```

The first import should insert 500 records; repeating it should skip duplicates. These are synthetic records for testing only.

### 4. Run the React frontend

In a new terminal:

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Open http://localhost:5173.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome |
| GET | `/health` | API/database health |
| POST | `/api/listings/bulk` | Insert a batch of listings |
| GET | `/api/listings` | List records; supports `search`, `city`, `category`, `source`, `limit`, `offset` |
| GET | `/api/dashboard/summary` | Total listings and distinct dimensions |
| GET | `/api/dashboard/city-wise` | Count by city |
| GET | `/api/dashboard/category-wise` | Count by category |
| GET | `/api/dashboard/source-wise` | Count by source |

### Bulk insert example

```json
{
  "listings": [
    {
      "business_name": "Example Cafe",
      "category": "Restaurant",
      "city": "Bhopal",
      "address": "MP Nagar, Bhopal",
      "phone": "+91-9876543210",
      "source": "Permitted Directory"
    }
  ]
}
```

### Scraping approach

The included `scripts/scrape_directory.py` is a configurable starter, not a universal scraper. Each permitted directory has different HTML selectors. Check the website's terms, robots rules, rate limits and applicable law before scraping. Do not bypass login, CAPTCHA, access controls or blocks. If scraping is not permitted or is blocked, use an approved API, licensed/open dataset, or clearly labeled sample data.

Example (replace selectors with those documented for a permitted site):

```bash
cd backend
python scripts/scrape_directory.py \
  --url "https://permitted-directory.example/listings" \
  --card ".business-card" --name ".business-name" \
  --category ".category" --city ".city" --address ".address" \
  --phone ".phone" --next "a.next" --pages 5 \
  --source "Permitted Directory" --output listings.csv
```

Then import:

```bash
python scripts/import_csv.py listings.csv
```

The scraper checks robots.txt, uses a descriptive user agent and pauses between pages. A robots allowance does not itself grant legal permission; review the site's terms too.

## Database dump

The schema is in `database/schema.sql`. To export schema and data after loading records:

```bash
mysqldump -u root -p business_listings > database/business_listings_dump.sql
```

Submit the generated dump with your GitHub repository if the evaluator expects the populated database export. Do not commit passwords or secrets.

## Demo video (3–5 minutes) outline

1. **30 sec:** Explain the architecture and project folders.
2. **45 sec:** Explain the permitted data collection approach and show the CSV fields; be transparent about whether data is live, licensed, or sample.
3. **60 sec:** Open `/docs`, demonstrate bulk insert and the analytics endpoints.
4. **60 sec:** Show the React KPI cards, city/category/source charts, refresh and search.
5. **30 sec:** Show MySQL table and README setup instructions.

## Challenges and design decisions

- Directory websites use different markup, so the scraper accepts CSS selectors instead of assuming one site structure.
- Duplicate prevention uses a unique business-name/city/address combination.
- Bulk insert is capped at 5,000 records per request to avoid excessively large requests.
- The frontend fetches analytics endpoints concurrently and displays an API connection error if the backend is unavailable.

## Before submission checklist

- [ ] Replace local database credentials with your own `.env` values (never commit `.env`).
- [ ] Use real, permitted or licensed business data if the evaluator expects scraped listings; otherwise disclose the included synthetic dataset.
- [ ] Verify at least 500 records in MySQL.
- [ ] Test all endpoints in Swagger/Postman.
- [ ] Run `npm run build` in `frontend`.
- [ ] Export the populated database using `mysqldump`.
- [ ] Record a 3–5 minute demo and add its link to the repository README.
- [ ] Push separate `frontend/` and `backend/` folders to GitHub.
