# Rental Market Pricing Analysis

A beginner-friendly data analytics project that explores rental listing prices across five Indian cities using SQL, Python, SQLite, CSV data, and an HTML dashboard.

> **Data disclaimer:** The bundled dataset is synthetic (simulated) and contains 800 rental listings. It is intended for learning and portfolio demonstration, not for making claims about actual rental-market prices. Prices are represented in Indian rupees (INR).

## Project overview

The project investigates this business question:

**How do nightly rental prices vary across cities and room types, and how concentrated are listings among hosts with multiple properties?**

The analysis uses a dataset with 800 records across Mumbai, Bengaluru, Gurugram, Delhi, and Noida. It calculates summary statistics and presents a worked example in a browser-based dashboard.

## What this project includes

- Overall portfolio summary: listing count, average nightly price, and unique host count.
- City-level pricing: average nightly price by city.
- Room-type pricing: listing count and average nightly price for each room type.
- Host concentration: number and percentage of listings belonging to hosts with more than one listing.
- A Python runner that loads the CSV into an in-memory SQLite database and executes the SQL file.
- An HTML/CSS dashboard showing the worked example and results.

## Tools and technologies

- **SQL** — aggregation, `GROUP BY`, common table expressions (CTEs), and conditional logic with `CASE`.
- **Python 3.9+** — runs the analysis using the standard library.
- **SQLite** — executes queries against an in-memory database.
- **CSV** — stores the rental listing data.
- **HTML and CSS** — provide the dashboard.
- **JSON** — defines the database schema.

No third-party Python packages are required to run the supplied analysis script.

## Repository structure

```text
rental-market-pricing-analysis/
├── analysis.sql       # SQL queries used in the analysis
├── dashboard.html     # Browser-based results dashboard
├── listings.csv       # Synthetic rental listing dataset (800 rows)
├── README.md          # Project documentation
├── run_analysis.py    # Loads the CSV and executes analysis.sql
└── schema.json        # SQLite table schema
```

## Dataset description

The `listings.csv` file contains 800 synthetic rental listings and the following columns:

| Column | Description |
|---|---|
| `listing_id` | Unique identifier for a listing |
| `host_id` | Identifier for the host managing the listing |
| `city` | City where the listing is located |
| `room_type` | Type of accommodation: entire home, private room, or shared room |
| `nightly_price` | Simulated nightly price in INR |
| `available_days` | Number of days marked as available in the dataset |
| `rating` | Simulated listing rating |

The dataset has no missing values in the supplied file, and the `listing_id` values are unique. These checks describe this bundled sample only.

**Important:** `available_days` is not the same as booked days or occupancy. The dataset does not establish actual demand, revenue, or booking performance.

## How to run the project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/rental-market-pricing-analysis.git
cd rental-market-pricing-analysis
```

Replace `YOUR-USERNAME` with your GitHub username and use the repository URL you create.

### 2. Check Python

Python 3.9 or later is recommended.

```bash
python --version
```

### 3. Run the analysis

```bash
python run_analysis.py
```

The script reads `schema.json`, creates an in-memory SQLite database, imports `listings.csv`, and executes the statements in `analysis.sql`. It prints the query results in the terminal. The database is temporary and is not saved as a separate database file.

### 4. Open the dashboard

Open `dashboard.html` in a web browser. It displays the worked example, summary metrics, city pricing, room-type pricing, and host concentration results.

### 5. Run the SQL separately (optional)

You can also create a SQLite database in a SQL editor, create the table using the structure in `schema.json`, import `listings.csv`, and execute `analysis.sql`.

## Results from the supplied dataset

The following values were reproduced by running `python run_analysis.py` against the bundled CSV file.

### Overall summary

| Metric | Result |
|---|---:|
| Listings | 800 |
| Average nightly price | ₹3,336 |
| Unique hosts | 348 |

### Average nightly price by city

| City | Average nightly price |
|---|---:|
| Mumbai | ₹4,468 |
| Bengaluru | ₹3,529 |
| Gurugram | ₹3,247 |
| Delhi | ₹2,575 |
| Noida | ₹2,550 |

Mumbai has the highest average nightly price in this simulated sample. A city-level average alone does not explain why prices differ; room-type mix and other factors should be considered before drawing conclusions.

### Pricing by room type

| Room type | Listings | Average nightly price |
|---|---:|---:|
| Entire home | 393 | ₹4,437 |
| Private room | 310 | ₹2,532 |
| Shared room | 97 | ₹1,447 |

Entire homes have the highest average nightly price among the three room types in this sample.

### Host concentration

| Metric | Result |
|---|---:|
| Listings belonging to hosts with more than one listing | 696 |
| Share of all listings | 87.0% |

This measures the share of listings associated with multi-listing hosts. It does not mean that 87% of hosts have multiple listings.

## Current scope and possible extensions

The supplied SQL currently calculates the overall summary, average price by city, average price by room type, and multi-listing host share.

The following are useful next steps, but are **not implemented in the supplied SQL/Python analysis yet**:

1. Compare room types within each city to make more like-for-like comparisons.
2. Calculate median prices and compare them with mean prices.
3. Examine the relationship between ratings and nightly prices.
4. Develop a launch-price range with clearly stated assumptions and limitations.
5. Add automated data-quality checks and exportable analysis results.

Do not describe these extensions as completed until you have implemented and tested them.

## Skills demonstrated

- Reading and understanding a structured CSV dataset.
- Defining a relational table schema.
- Writing SQL aggregation queries with `COUNT`, `AVG`, `ROUND`, and `GROUP BY`.
- Using a CTE and conditional aggregation with `CASE`.
- Loading CSV data into SQLite with Python's standard library.
- Presenting analysis results in an HTML dashboard.
- Explaining findings while acknowledging data limitations.

## Author and project ownership

Created and maintained by **YOUR NAME**.

This repository documents the work included in the files and any improvements made by the author. If you adapted a starter project, template, or externally supplied dataset, acknowledge that source here and describe which parts you personally changed or implemented.

## License

No license is specified by default. If you want others to reuse this project, choose and add a license file after checking that you have the right to license all included materials and data.
