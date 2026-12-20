# DEX Activity Dashboard

An interactive blockchain analytics dashboard for monitoring and analysing trading activity on Uniswap V3.

Built with Python, PostgreSQL, Pandas, Streamlit and Plotly, this project transforms on-chain swap data into meaningful trading metrics and interactive visualisations.

The dashboard currently focuses on historical activity within the Uniswap V3 WETH/USDC 0.05% liquidity pool on Ethereum Mainnet.

## Dashboard Preview

![DEX Activity Dashboard](images/dashboard_overview.png)

## Project Overview

This project analyses swap activity from a Uniswap V3 liquidity pool, providing insights into trading volume, transaction frequency, trade sizes, swap direction and temporal activity patterns.

The dashboard connects to a PostgreSQL database populated by a separate blockchain data collection pipeline.

The current dataset contains 49,996 validated swaps collected across the period 18 December 2025 – 18 December 2026.

The application provides an interactive interface for exploring historical DEX activity through key performance indicators, charts and transaction-level information.

## Key Features

### Trading Metrics

Four headline metrics provide an overview of pool activity:

- Total trading volume (USD).
- Total number of swaps.
- Average trade size (USD).
- Buy/sell swap-count imbalance.

### Interactive Visualisations

Seven Plotly visualisations explore different aspects of trading activity:

1. **Monthly Trading Volume** – Total USD trading volume aggregated by month.
2. **Monthly Swap Frequency** – Number of swaps occurring each month.
3. **Average Trade Size** – Average USD value per swap, calculated monthly.
4. **Buy vs Sell Activity** – Monthly comparison of Buy WETH and Sell WETH swap counts.
5. **Largest Swaps** – Visualisation of the ten largest swaps by USD value.
6. **Hourly Activity** – Swap frequency across the 24 hours of the day (UTC).
7. **Daily Activity** – Swap frequency across each day of the week.

A transaction-level table also provides details of the ten largest swaps.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development and data processing |
| PostgreSQL | Relational database and data storage |
| SQLAlchemy | Database connectivity |
| Psycopg 3 | PostgreSQL database adapter |
| Pandas | Data manipulation, aggregation and analysis |
| NumPy | Numerical operations and trade classification |
| Plotly | Interactive data visualisations |
| Streamlit | Dashboard application |
| Jupyter Notebook | Exploratory data analysis |

## Data Source

**Blockchain:** Ethereum Mainnet  
**Protocol:** Uniswap V3  
**Liquidity Pool:** WETH / USDC  
**Fee Tier:** 0.05%

**Pool Address:**

`0x88e6a0c2ddd26feeb64f039a2c41296fcb3f5640`

The underlying swap data is collected using The Graph and stored in PostgreSQL.

The collection pipeline is maintained separately:

[DEX Activity Data Collection Pipeline](https://github.com/rafi-788/dex-activity-project)

### Swap Direction Classification

Swap direction is derived from the token amount signs:

- Buy WETH: USDC enters the pool and WETH leaves.
- Sell WETH: WETH enters the pool and USDC leaves.

This classification describes the direction of the pool swap, not necessarily the trader's overall investment strategy.

The number of Buy WETH and Sell WETH swaps is used to calculate swap-count imbalance. This should not be confused with USD trading-volume imbalance.

## Project Architecture

The application separates data collection, storage, analysis and visualisation.

```text
          UNISWAP V3
               |
               v
      THE GRAPH API
               |
               v
      DATA COLLECTION
       (Separate Repo)
               |
               v
          POSTGRESQL
               |
               v
          DATABASE.PY
               |
               v
           ANALYSIS.PY
               |
               v
            CHARTS.PY
               |
               v
             APP.PY
               |
               v
       STREAMLIT DASHBOARD
```

### Application Modules

| File | Responsibility |
|---|---|
| `database.py` | PostgreSQL connection management |
| `analysis.py` | Data retrieval, aggregation and analytical calculations |
| `charts.py` | Reusable Plotly visualisation functions |
| `app.py` | Streamlit application and dashboard layout |
| `database_exploration.ipynb` | Exploratory data analysis and testing |
| `test_connection.py` | Database connectivity testing |

## Installation and Setup

### Requirements

- Python 3.13
- PostgreSQL
- Git
- Access to a PostgreSQL database containing the required swap dataset

### 1. Clone the repository

```bash
git clone https://github.com/rafi-788/dex-activity-dashboard.git

cd dex-activity-dashboard
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows using Git Bash:

```bash
source .venv/Scripts/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure database credentials

Create a `.env` file in the project root.

Add your PostgreSQL connection details:

```env
DB_USER=your_database_username
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=dex_activity
```

Replace the example values with your own database credentials.

**Important:** Never commit your `.env` file or expose database credentials publicly.

### 5. Launch the dashboard

Run:

```bash
streamlit run app.py
```

The dashboard should open in your browser at:

```text
http://localhost:8501
```

## Future Development Roadmap

The current application provides historical DEX analytics. Future development will expand its analytical capabilities and move towards continuous blockchain monitoring.

### 1. Machine Learning Integration

Integrate an anomaly detection model developed as a separate machine learning project.

Planned functionality:

- Identify unusual swap activity and transaction sizes.
- Display flagged transactions and anomaly scores.
- Explore anomaly severity and historical patterns.
- Introduce interactive anomaly investigation within the dashboard.

### 2. Live Data Integration

Extend the existing data collection pipeline to continuously ingest new swap activity.

Planned functionality:

- Incremental collection of newly confirmed swaps.
- Scheduled database updates, initially targeting intervals such as hourly or every 10 minutes.
- Automatic dashboard data refresh.
- Exploration of near-real-time blockchain event monitoring using WebSocket subscriptions.

### Long-Term Objective

Evolve the application into a live Web3 analytics and monitoring platform combining descriptive analytics, machine learning and continuously updated on-chain data.

## Author

Developed as part of a portfolio of practical Data Science, Machine Learning and Web3 development projects.

**GitHub:** [rafi-788](https://github.com/rafi-788)

**Related Project:** [DEX Activity Data Collection Pipeline](https://github.com/rafi-788/dex-activity-project)