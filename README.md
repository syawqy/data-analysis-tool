# Sales Data Analysis Tool

A comprehensive Python script for cleaning, analyzing, and visualizing e-commerce sales data.

## Features

### Data Cleaning
- **Remove Duplicates**: Automatically identifies and removes duplicate rows
- **Handle Missing Values**: 
  - Fills missing product names with "Unknown"
  - Fills missing quantities with 0
- **Standardize Dates**: Converts various date formats (MM/DD/YYYY, DD-MM-YYYY, etc.) to YYYY-MM-DD format

### Data Analysis
- **Total Sales Calculation**: Computes total sales per product (Quantity × Price)
- **Top Products Identification**: Identifies the top 5 products by sales volume
- **Monthly Trends**: Calculates monthly sales totals for trend analysis
- **Comprehensive Summary**: Provides detailed analysis summary with key metrics

### Data Visualization
- **Product Sales Bar Chart**: Visual representation of total sales by product
- **Monthly Trends Line Chart**: Shows sales trends over time
- **High-Quality Output**: Charts saved as PNG files with 300 DPI resolution

## Installation

1. Clone or download this repository
2. Install required dependencies:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install pandas matplotlib
```

## Usage

### Basic Usage
```bash
python sales_analysis.py
```
This will process the default `sales.csv` file.

### Custom Input File
```bash
python sales_analysis.py your_sales_data.csv
```

### Command Line Help
```bash
python sales_analysis.py --help
```

## Input Data Format

The script expects a CSV file with the following columns:
- `OrderID`: Unique identifier for each order
- `Product`: Product name (can have missing values)
- `Quantity`: Number of items ordered (can have missing values)
- `Price`: Price per item
- `OrderDate`: Order date in various formats

### Supported Date Formats
- MM/DD/YYYY (e.g., 05/01/2024)
- DD/MM/YYYY (e.g., 01/05/2024)
- MM-DD-YYYY (e.g., 05-01-2024)
- DD-MM-YYYY (e.g., 01-05-2024)
- And variations with single digits

## Output Files

The script generates the following output files:

1. **sales_cleaned.csv**: Cleaned version of the input data
2. **product_sales.png**: Bar chart showing total sales by product
3. **monthly_trends.png**: Line chart showing monthly sales trends

## Sample Output

```
SALES ANALYSIS SUMMARY
==================================================

Total Revenue: $367,859.29
Number of Products: 11
Analysis Period: 2024-01 to 2024-12

Top 5 Products by Sales:
1. Webcam: $59,188.26
2. Headphones: $40,961.79
3. Mouse: $40,191.00
4. Tablet: $36,281.83
5. Printer: $35,927.37

Monthly Sales Summary:
Highest Month: 2024-05 ($48,729.15)
Lowest Month: 2024-07 ($10,413.91)
Average Monthly Sales: $30,654.94
```

## Code Structure

The script is organized into modular functions:

- `clean_data()`: Handles data cleaning operations
- `standardize_date()`: Converts dates to standard format
- `analyze_data()`: Performs sales analysis
- `create_visualizations()`: Generates charts
- `save_cleaned_data()`: Saves cleaned data to CSV
- `print_summary()`: Displays analysis results
- `main()`: Orchestrates the entire process

## Requirements

- Python 3.7+
- pandas >= 2.0.0
- matplotlib >= 3.5.0

## Error Handling

The script includes comprehensive error handling for:
- Missing input files
- Invalid date formats
- Data parsing errors
- File I/O operations

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this tool.

## License

This project is open source and available under the MIT License.