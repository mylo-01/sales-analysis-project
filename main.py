from sales_analysis_project import generate_dummy_data, store_data_in_postgres, extract_data, plot_sales, predict_sales

def main():
    # Dummy data generation
    sales_data = generate_dummy_data()
    store_data_in_postgres(sales_data)
    
    # Extract and analyze data
    yearly_sales = extract_data()
    print("Yearly Sales Summary:")
    print(yearly_sales)
    
    # Plot sales
    plot_sales(yearly_sales)
    
    # Predictions
    predict_sales(yearly_sales)
    
if __name__ == "__main__":
    main()