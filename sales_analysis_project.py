# Import statements
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sqlalchemy import create_engine
import uuid
import random
from datetime import datetime

# For what?
# data handling (Pandas, NumPy),
# plotting (Matplotlib, Seaborn), 
# machine learning (LinearRegression),
# database connection (SQLAlchemy) and
# utilities (UUID for IDs, random for dummy data).

# Set a seed for getting the same results down the line:
np.random.seed(42)
random.seed(42)

# Generate random dummy sales data for construction materials store (22-25)
def generate_dummy_data():
    data = []
    products = ['Cement', 'Steel Rebar', 'Concrete blocks', 'Sand', 'Gravel']
    for year in range (2000, 2026):
        for month in range (1, 13):
            for product in products:
                #random but with a small upward trend
                base_sales = random.uniform(50000, 200000) * (1 + (year - 2000) * 0.02)
                data.append({
                    'sale_id': str(uuid.uuid4()),
                    'sale_date': f'{year}-{month:02d}-01',
                    'product': product,
                    'sales_mxn': round(base_sales, 2)
                })
    return pd.DataFrame(data)

# Connect to PostgreSQL and store data
# Step 2: Connect to PostgreSQL and store data
def store_data_in_postgres(df):
    engine = create_engine('postgresql+psycopg2://sales_user:project5432@localhost:5432/sales_db')
    # Create table and insert data (replaces if exists)
    df.to_sql('sales', engine, if_exists='replace', index=False)
    print("Data stored in PostgreSQL database.")
    
# MORE FUNCTIONS

# Extract    
def extract_data():
    engine = create_engine('postgresql+psycopg2://sales_user:project5432@localhost:5432/sales_db')
    query = """
    SELECT EXTRACT(YEAR FROM TO_DATE(sale_date, 'YYYY-MM-DD')) AS year, 
           SUM(sales_mxn) AS total_sales
    FROM sales
    GROUP BY year
    ORDER BY year;
    """
    yearly_sales = pd.read_sql(query, engine)
    return yearly_sales

# Graph trends
def plot_sales(yearly_sales):
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=yearly_sales, x='year', y='total_sales', marker='o')
    plt.title('Annual Sales Trends (2000–2025) - Construction Materials Store')
    plt.xlabel('Year')
    plt.ylabel('Total Sales (MXN)')
    plt.grid(True)
    plt.savefig('sales_trend.png')
    plt.show()
    
# Predictions for 2026 using linear regression
def predict_sales(yearly_sales):
    X = yearly_sales['year'].values.reshape(-1, 1)
    y = yearly_sales['total_sales'].values
    
    model = LinearRegression()
    model.fit(X, y)
    
    # Prediction
    pred_2026 = model.predict([[2026]])
    print(f"predicted sales for 2026: {pred_2026[0]:,.2f} MXN")
    
    # Plot historical + prediction
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=yearly_sales, x='year', y='total_sales', marker='o', label='Historical Sales')
    plt.scatter([2026], pred_2026, color='red', label='Predicted 2026 Sales')
    plt.title('Sales Trend with 2026 Prediction')
    plt.xlabel('Year')
    plt.ylabel('Total Sales (MXN)')
    plt.legend()
    plt.grid(True)
    plt.savefig('sales_prediction.png')
    plt.show() 