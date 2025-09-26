# Sales Analysis Project

This project is a hands-on data analytics simulation for a fictional construction materials store in Mexico. It generates dummy sales data (2000–2025) in Mexican Pesos (MXN), stores it in a PostgreSQL database, visualizes annual sales trends, and predicts 2026 sales using linear regression. The project uses Python, PostgreSQL, and DBeaver, with UV for virtual environment management.

![Sales Trend](sales_trend.png)
![Sales Prediction](sales_prediction.png)

## Features
- **Data Generation**: Creates dummy sales data for products like Cement, Steel Rebar, and Concrete Blocks.
- **Database Storage**: Stores data in a PostgreSQL database (`sales_db`) using SQLAlchemy.
- **Data Analysis**: Aggregates sales by year using SQL queries.
- **Visualization**: Plots annual sales trends (2000–2025) with Matplotlib and Seaborn.
- **Prediction**: Uses linear regression (scikit-learn) to predict 2026 sales.

## Prerequisites
- **Python 3.8+**: Install from [python.org](https://www.python.org/downloads/).
- **UV**: For virtual environment and dependency management ([install UV](https://docs.astral.sh/uv/)).
- **PostgreSQL 14+**: Install from [postgresql.org](https://www.postgresql.org/download/) or your package manager.
- **DBeaver**: For database management ([download](https://dbeaver.io/download/)).
- **Git**: To clone and manage the repository ([install Git](https://git-scm.com/downloads)).

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd sales-analysis-project
```

### 2. Set Up PostgreSQL
1. Install PostgreSQL and ensure it’s running (e.g., Windows Services > `postgresql-x64-XX`).
2. Open DBeaver and create a database:
   - Connect as the `postgres` user (default admin).
   - Create a new database named `sales_db`:
     ```sql
     CREATE DATABASE sales_db
     WITH 
     OWNER = sales_user
     ENCODING = 'UTF8'
     CONNECTION LIMIT = -1;
     ```
3. Create the `sales_user` role:
   ```sql
   CREATE ROLE sales_user WITH LOGIN PASSWORD 'project5432';
   ```
4. Grant privileges:
   ```sql
   \c sales_db
   GRANT ALL ON SCHEMA public TO sales_user;
   GRANT CONNECT ON DATABASE sales_db TO sales_user;
   ```
5. In DBeaver’s PostgreSQL driver settings, enable “Show all databases” to ensure `sales_db` is visible.

### 3. Set Up the Virtual Environment
1. Create a virtual environment with UV:
   ```bash
   uv venv
   ```
2. Activate the environment:
   - Windows: `.\.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`
3. Install dependencies:
   ```bash
   uv add pandas numpy matplotlib seaborn scikit-learn sqlalchemy psycopg2-binary
   ```

### 4. Project Structure
- `sales_analysis_project.py`: Core functions for data generation, database storage, analysis, and visualization.
- `main.py`: Entry point to run the project.
- `sales_trend.png`: Output plot of annual sales trends.
- `sales_prediction.png`: Output plot with 2026 prediction.

### 5. Run the Project
1. Ensure PostgreSQL is running and `sales_db` is set up.
2. In the terminal (with the virtual environment active), run:
   ```bash
   python main.py
   ```
3. Expected output:
   - “Data stored in PostgreSQL database.”
   - Yearly sales summary (2000–2025).
   - Two plots: `sales_trend.png` (trends) and `sales_prediction.png` (with 2026 prediction).
   - Predicted 2026 sales (e.g., “Predicted sales for 2026: X,XXX,XXX.XX MXN”).

### 6. Verify in DBeaver
1. Connect to `sales_db` using `sales_user:project5432`.
2. Check the `sales` table: `sales_db > Schemas > public > Tables > sales`.
3. View data: Right-click `sales` > View Data.
4. Run:
   ```sql
   SELECT EXTRACT(YEAR FROM TO_DATE(sale_date, 'YYYY-MM-DD')) AS year, 
          SUM(sales_mxn) AS total_sales
   FROM sales
   GROUP BY year
   ORDER BY year;
   ```

## Notes
- The credentials `sales_user:project5432` are placeholders for a local PostgreSQL instance. Replace with your own secure credentials for production use.
- The random seed (`np.random.seed(42)` and `random.seed(42)`) ensures reproducible dummy data.
- Screenshots of the plots are included (`sales_trend.png`, `sales_prediction.png`).

## Troubleshooting
- **ModuleNotFoundError**: Ensure the virtual environment is active and dependencies are installed (`uv pip list`).
- **Database Connection Error**: Verify PostgreSQL is running, credentials match, and `sales_db` exists.
- **Plots Not Showing**: Ensure Matplotlib uses the `TkAgg` backend (`plt.switch_backend('TkAgg')`) or close the first plot to see the second.
