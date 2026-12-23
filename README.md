# Sales Analytics Dashboard

## Project Overview

This project analyzes Superstore sales data to identify
sales trends, profitability, regional performance,
customer behavior, and top-performing products.

An interactive dashboard was developed using Python
and Streamlit to support data-driven business decisions.

## Project Objectives

- Clean and preprocess sales data.
- Perform exploratory data analysis (EDA).
- Analyze sales and profit performance.
- Identify top-performing products and customers.
- Analyze monthly sales trends.
- Build an interactive sales dashboard.
- Generate actionable business insights.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Visual Studio Code

## Dataset

The project uses the Superstore Sales dataset,
covering sales transactions from 2014 to 2017.

The dataset includes:

- Order ID and Order Date
- Customer ID and Segment
- Product Name and Category
- Region and State
- Sales, Profit, Quantity and Discount

## Key Performance Indicators

| Metric | Value |
|---|---:|
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Total Orders | 5,009 |
| Total Quantity | 37,873 |
| Profit Margin | 12.47% |
| Average Order Value | $458.61 |

## Dashboard Features

- Interactive region filter
- Interactive category filter
- Customer segment filter
- Sales and profit KPI cards
- Category-wise sales analysis
- Region-wise sales analysis
- Category-wise profit analysis
- Region-wise profit analysis
- Monthly sales trends
- Top 10 products by sales
- Customer segment analysis
- Dataset preview

## Key Business Insights

1. Technology generates the highest sales,
   approximately $836,154.

2. Technology is the most profitable category,
   generating approximately $145,455 in profit.

3. Furniture generates high sales but relatively
   low profit, indicating a need to review pricing,
   discounts and costs.

4. The West region leads in both sales and profit.

5. The Consumer segment contributes approximately
   50.6% of total sales.

6. The Canon imageCLASS 2200 Advanced Copier
   is the highest-selling product by revenue.

7. Monthly sales show fluctuations and an overall
   upward trend during the analyzed period.

## Business Recommendations

- Focus on high-performing Technology products.
- Review Furniture pricing and discount strategies.
- Improve sales performance in the South region.
- Strengthen customer retention strategies.
- Maintain sufficient inventory for top-selling products.
- Use historical sales trends for business planning.

## Project Files

- analysis.py - Data cleaning and preprocessing
- eda.py - Exploratory data analysis and visualization
- dashboard.py - Interactive Streamlit dashboard
- business_insights.py - Business performance analysis
- data/cleaned_sales.csv - Cleaned sales dataset
- README.md - Project documentation

## How to Run the Project

Install the required Python libraries:

```bash
pip install pandas numpy matplotlib seaborn streamlit
```

Run the Streamlit dashboard:

```bash
python -m streamlit run dashboard.py
```

Open the local URL displayed in the terminal.

## Conclusion

This project demonstrates practical skills in data
cleaning, data analysis, data visualization, business
intelligence and interactive dashboard development.

The dashboard helps businesses understand sales
performance, identify opportunities and make
informed decisions.

## Author

Developed as a Data Analytics Portfolio Project.