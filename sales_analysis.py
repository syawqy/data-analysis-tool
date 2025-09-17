#!/usr/bin/env python3
"""
Sales Data Analysis Script

This script cleans, analyzes, and visualizes sales data from a CSV file.
It performs the following operations:
1. Data Cleaning: Remove duplicates, handle missing values, standardize dates
2. Data Analysis: Calculate sales totals, identify top products, monthly trends
3. Data Visualization: Create bar chart and line chart

Usage:
    python sales_analysis.py [input_file]
    
If no input file is specified, defaults to 'sales.csv'
"""

import pandas as pd
import matplotlib.pyplot as plt
import argparse
import sys
from datetime import datetime
import re


def clean_data(df):
    """
    Clean the sales data by removing duplicates, handling missing values,
    and standardizing date formats.
    
    Args:
        df (pandas.DataFrame): Raw sales data
        
    Returns:
        pandas.DataFrame: Cleaned sales data
    """
    print("Starting data cleaning...")
    
    # Create a copy to avoid modifying the original
    cleaned_df = df.copy()
    
    # Remove duplicate rows
    initial_rows = len(cleaned_df)
    cleaned_df = cleaned_df.drop_duplicates()
    duplicates_removed = initial_rows - len(cleaned_df)
    print(f"Removed {duplicates_removed} duplicate rows")
    
    # Handle missing values
    # Fill missing product names with "Unknown"
    cleaned_df['Product'] = cleaned_df['Product'].fillna('Unknown')
    
    # Fill missing quantities with 0
    cleaned_df['Quantity'] = cleaned_df['Quantity'].fillna(0)
    
    # Count missing values handled
    missing_products = df['Product'].isna().sum()
    missing_quantities = df['Quantity'].isna().sum()
    print(f"Filled {missing_products} missing product names with 'Unknown'")
    print(f"Filled {missing_quantities} missing quantities with 0")
    
    # Standardize date formats to YYYY-MM-DD
    cleaned_df['OrderDate'] = cleaned_df['OrderDate'].apply(standardize_date)
    
    print("Data cleaning completed")
    return cleaned_df


def standardize_date(date_str):
    """
    Convert various date formats to YYYY-MM-DD format.
    
    Args:
        date_str (str): Date string in various formats
        
    Returns:
        str: Standardized date in YYYY-MM-DD format
    """
    if pd.isna(date_str):
        return date_str
    
    # Common date patterns
    patterns = [
        r'(\d{2})/(\d{2})/(\d{4})',  # MM/DD/YYYY or DD/MM/YYYY
        r'(\d{2})-(\d{2})-(\d{4})',  # MM-DD-YYYY or DD-MM-YYYY
        r'(\d{1,2})/(\d{1,2})/(\d{4})',  # M/D/YYYY or D/M/YYYY
        r'(\d{1,2})-(\d{1,2})-(\d{4})',  # M-D-YYYY or D-M-YYYY
    ]
    
    for pattern in patterns:
        match = re.match(pattern, str(date_str))
        if match:
            part1, part2, year = match.groups()
            
            # Try to determine if it's MM/DD or DD/MM format
            # If first part > 12, it's likely DD/MM
            if int(part1) > 12:
                day, month = part1, part2
            elif int(part2) > 12:
                month, day = part1, part2
            else:
                # Ambiguous case, assume MM/DD (US format)
                month, day = part1, part2
            
            try:
                # Validate and format the date
                date_obj = datetime(int(year), int(month), int(day))
                return date_obj.strftime('%Y-%m-%d')
            except ValueError:
                # If invalid, try swapping month and day
                try:
                    date_obj = datetime(int(year), int(day), int(month))
                    return date_obj.strftime('%Y-%m-%d')
                except ValueError:
                    print(f"Warning: Could not parse date '{date_str}'")
                    return date_str
    
    print(f"Warning: Unrecognized date format '{date_str}'")
    return date_str


def analyze_data(df):
    """
    Perform data analysis on the cleaned sales data.
    
    Args:
        df (pandas.DataFrame): Cleaned sales data
        
    Returns:
        tuple: (product_sales, top_products, monthly_sales)
    """
    print("Starting data analysis...")
    
    # Calculate total sales per product (Quantity * Price)
    df['TotalSales'] = df['Quantity'] * df['Price']
    product_sales = df.groupby('Product')['TotalSales'].sum().sort_values(ascending=False)
    
    # Identify top 5 products by sales volume
    top_products = product_sales.head(5)
    
    # Calculate monthly sales totals
    # Convert OrderDate to datetime for proper grouping
    df['OrderDate'] = pd.to_datetime(df['OrderDate'], errors='coerce')
    df['YearMonth'] = df['OrderDate'].dt.to_period('M')
    monthly_sales = df.groupby('YearMonth')['TotalSales'].sum().sort_index()
    
    print(f"Analysis completed:")
    print(f"- Total products analyzed: {len(product_sales)}")
    print(f"- Top 5 products by sales: {list(top_products.index)}")
    print(f"- Monthly data points: {len(monthly_sales)}")
    
    return product_sales, top_products, monthly_sales


def create_visualizations(product_sales, monthly_sales):
    """
    Create and save visualization charts.
    
    Args:
        product_sales (pandas.Series): Total sales per product
        monthly_sales (pandas.Series): Monthly sales totals
    """
    print("Creating visualizations...")
    
    # Set up the plotting style
    plt.style.use('default')
    plt.rcParams['figure.figsize'] = (12, 8)
    
    # 1. Bar chart of total sales per product
    plt.figure(figsize=(14, 8))
    product_sales.plot(kind='bar', color='skyblue', edgecolor='navy', alpha=0.7)
    plt.title('Total Sales by Product', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Product', fontsize=12)
    plt.ylabel('Total Sales ($)', fontsize=12)
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig('product_sales.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 2. Line chart of monthly sales trends
    plt.figure(figsize=(14, 8))
    monthly_sales.plot(kind='line', marker='o', linewidth=2, markersize=6, color='darkgreen')
    plt.title('Monthly Sales Trends', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Total Sales ($)', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('monthly_trends.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("Visualizations saved:")
    print("- product_sales.png (Bar chart of total sales per product)")
    print("- monthly_trends.png (Line chart of monthly sales trends)")


def save_cleaned_data(df, output_file='sales_cleaned.csv'):
    """
    Save the cleaned data to a CSV file.
    
    Args:
        df (pandas.DataFrame): Cleaned sales data
        output_file (str): Output file name
    """
    df.to_csv(output_file, index=False)
    print(f"Cleaned data saved to {output_file}")


def print_summary(product_sales, top_products, monthly_sales):
    """
    Print a summary of the analysis results.
    
    Args:
        product_sales (pandas.Series): Total sales per product
        top_products (pandas.Series): Top 5 products by sales
        monthly_sales (pandas.Series): Monthly sales totals
    """
    print("\n" + "="*50)
    print("SALES ANALYSIS SUMMARY")
    print("="*50)
    
    print(f"\nTotal Revenue: ${product_sales.sum():,.2f}")
    print(f"Number of Products: {len(product_sales)}")
    print(f"Analysis Period: {monthly_sales.index.min()} to {monthly_sales.index.max()}")
    
    print("\nTop 5 Products by Sales:")
    for i, (product, sales) in enumerate(top_products.items(), 1):
        print(f"{i}. {product}: ${sales:,.2f}")
    
    print("\nMonthly Sales Summary:")
    print(f"Highest Month: {monthly_sales.idxmax()} (${monthly_sales.max():,.2f})")
    print(f"Lowest Month: {monthly_sales.idxmin()} (${monthly_sales.min():,.2f})")
    print(f"Average Monthly Sales: ${monthly_sales.mean():,.2f}")


def main():
    """
    Main function to orchestrate the entire sales analysis process.
    """
    # Set up argument parser
    parser = argparse.ArgumentParser(
        description='Clean, analyze, and visualize sales data from CSV file'
    )
    parser.add_argument(
        'input_file', 
        nargs='?', 
        default='sales.csv',
        help='Input CSV file path (default: sales.csv)'
    )
    
    args = parser.parse_args()
    input_file = args.input_file
    
    try:
        # Load the data
        print(f"Loading data from {input_file}...")
        df = pd.read_csv(input_file)
        print(f"Loaded {len(df)} rows and {len(df.columns)} columns")
        
        # Clean the data
        cleaned_df = clean_data(df)
        
        # Save cleaned data
        save_cleaned_data(cleaned_df)
        
        # Analyze the data
        product_sales, top_products, monthly_sales = analyze_data(cleaned_df)
        
        # Create visualizations
        create_visualizations(product_sales, monthly_sales)
        
        # Print summary
        print_summary(product_sales, top_products, monthly_sales)
        
        print("\nSales analysis completed successfully!")
        print("Output files generated:")
        print("- sales_cleaned.csv (cleaned data)")
        print("- product_sales.png (bar chart)")
        print("- monthly_trends.png (line chart)")
        
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
        print("Please check the file path and try again.")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()