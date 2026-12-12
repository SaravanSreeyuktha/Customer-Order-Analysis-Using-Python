# CUSTOMER ORDER ANALYSIS PROJECT
## Final Project Report

## 1. Project Introduction

The Customer Order Analysis project focuses on analyzing an online retail dataset to understand customer purchasing behavior, product performance, and business revenue.

The project uses Python programming concepts and data analysis libraries to process transaction records, classify customers based on spending, identify popular products, analyze product categories, and generate meaningful business insights.

The analysis helps businesses understand customer preferences, identify sales trends, and make data-driven decisions to improve business performance and customer satisfaction.

## 2. Project Objectives

The main objectives of this project are:

- Analyze customer purchasing behavior and spending patterns.
- Identify high-value, medium-value, and low-value customers.
- Determine the most popular products based on quantity sold.
- Identify products generating the highest revenue.
- Analyze revenue across different product categories.
- Understand country-wise sales performance.
- Calculate important business performance metrics.
- Generate visualizations to present analytical findings.

## 3. Dataset Description

The project uses the **Online Retail II dataset**, which contains online retail transaction records.

The original dataset contains 1,067,371 records and 8 columns.

### Dataset Columns

| Column | Description |
|---|---|
| Invoice | Invoice number |
| StockCode | Product identification code |
| Description | Product description |
| Quantity | Number of products purchased |
| InvoiceDate | Date of transaction |
| Price | Unit price |
| Customer ID | Unique customer identification |
| Country | Customer's country |

**Original records:** 1,067,371  
**Original columns:** 8

The Excel dataset was processed and combined into a CSV file for further analysis.

## 4. Technologies and Python Concepts Used

### Technologies and Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- OpenPyXL
- Visual Studio Code (VS Code)

### Python Concepts

The following Python concepts were applied:

- Lists
- Tuples
- Dictionaries
- Sets
- Loops
- Conditional statements
- Functions
- Data aggregation
- Data filtering and sorting

These concepts were used to organize, process, classify, and analyze customer order information.

## 5. Data Cleaning and Preprocessing

Data cleaning was performed to improve the quality and reliability of the transaction dataset before analysis.

The following operations were performed:

1. Loaded the Online Retail II dataset.
2. Identified missing values in important columns.
3. Removed records with missing customer IDs and product descriptions where required.
4. Identified and removed duplicate records.
5. Excluded cancelled invoices.
6. Excluded transactions containing negative or invalid quantities.
7. Removed records with invalid or non-positive prices.
8. Created a new column called `TotalAmount` to calculate transaction value.

The transaction amount was calculated using:

**TotalAmount = Quantity × Price**

### Data Cleaning Results

| Description | Records |
|---|---:|
| Original records | 1,067,371 |
| Duplicate records identified | 34,335 |
| Cancelled invoice records identified | 19,494 |
| Returned or negative-quantity records identified | 22,950 |
| Final cleaned records | 779,425 |

*Note: The identified cleaning counts may overlap because a transaction can satisfy more than one cleaning condition. The final cleaned record count represents the dataset remaining after all applicable cleaning operations.*

The cleaned dataset was saved as:

`output/cleaned_orders.csv`

## 6. Customer Analysis

Customer analysis was performed to understand purchasing behavior and identify customers based on their total spending.

A total of **5,878 unique customers** were identified in the cleaned dataset.

Each customer was analyzed using metrics such as:

- Total spending
- Number of distinct invoices
- Total quantity purchased
- Average order value

Customers were classified into three categories based on their total spending.

### Customer Classification

| Customer Category | Number of Customers |
|---|---:|
| Low Value | 1,940 |
| Medium Value | 1,998 |
| High Value | 1,940 |
| **Total** | **5,878** |

### Customer Spending Thresholds

The following spending thresholds were used:

- **Low Value:** Spending below £455.04
- **Medium Value:** Spending between £455.04 and £1,610.09
- **High Value:** Spending above £1,610.09

The analysis also identified the top 10 customers based on their total spending.

This classification helps businesses identify valuable customers, understand spending patterns, and develop targeted marketing and customer retention strategies.

## 7. Product Analysis

Product analysis was performed to identify popular products and products contributing the highest revenue.

The analysis considered product descriptions, quantities sold, and total revenue.

### 7.1 Top 10 Most Popular Products

The following products recorded the highest sales quantities:

1. WORLD WAR 2 GLIDERS ASSTD DESIGNS
2. WHITE HANGING HEART T-LIGHT HOLDER
3. PAPER CRAFT, LITTLE BIRDIE
4. ASSORTED COLOUR BIRD ORNAMENT
5. MEDIUM CERAMIC TOP STORAGE JAR
6. JUMBO BAG RED RETROSPOT
7. BROCADE RING PURSE
8. PACK OF 60 PINK PAISLEY CAKE CASES
9. 60 TEATIME FAIRY CAKE CASES
10. PACK OF 72 RETRO SPOT CAKE CASES

The most popular product was **WORLD WAR 2 GLIDERS ASSTD DESIGNS**, with approximately 105,185 units sold.

### 7.2 Top Revenue-Generating Products

Product revenue was calculated using quantity multiplied by unit price.

The leading revenue-generating product was **REGENCY CAKESTAND 3 TIER**, generating approximately £277,656.25.

This analysis helps identify products that contribute significantly to sales volume and business revenue.

## 8. Product Category Analysis

Products were classified into different categories based on keywords in their descriptions.

The following product categories were used:

- Fashion and Accessories
- Kitchen and Dining
- Storage and Household
- Lighting
- Gifts and Decorations
- Toys and Games
- Other

### Category Performance

| Product Category | Total Revenue (£) |
|---|---:|
| Other | 9,914,928.23 |
| Fashion and Accessories | 1,751,952.72 |
| Kitchen and Dining | 1,698,452.45 |
| Storage and Household | 1,388,300.20 |
| Lighting | 1,346,531.56 |
| Gifts and Decorations | 1,012,270.08 |
| Toys and Games | 262,369.03 |

The **Other** category generated the highest revenue, contributing approximately **57.06% of total revenue**.

This category includes products that were not matched by the existing keyword-based classification rules.

Further investigation of this category could help improve product classification accuracy and provide a more detailed understanding of product performance.

## 9. Country-Wise Analysis

Country-wise analysis was performed to understand the geographical distribution of sales and identify the strongest markets.

### Top 10 Countries by Revenue

1. United Kingdom
2. EIRE
3. Netherlands
4. Germany
5. France
6. Australia
7. Spain
8. Switzerland
9. Sweden
10. Denmark

The **United Kingdom** generated the highest revenue, approximately **£14.39 million**.

This indicates that the United Kingdom was the primary revenue-generating market in the analyzed dataset.

Country-wise analysis helps businesses identify their strongest markets and explore opportunities for geographical expansion.

## 10. Overall Business Metrics

The following business metrics were calculated from the cleaned dataset.

| Business Metric | Value |
|---|---:|
| Total Revenue | £17,374,804.27 |
| Total Products Sold | 10,513,952 |
| Total Invoices | 36,969 |
| Average Invoice Value | £469.98 |
| Unique Customers | 5,878 |

These metrics provide an overall understanding of the business's sales performance, customer base, and transaction activity.

## 11. Data Visualization and Dashboard

Matplotlib was used to create visualizations to present the analysis results clearly.

The final **Customer Order Analysis Dashboard** contains four major visualizations.

### Dashboard Components

1. **Revenue by Product Category:** Displays and compares the revenue generated by different product categories.
2. **Top 10 Most Popular Products:** Shows the products with the highest quantities sold.
3. **Customer Classification:** Represents the distribution of customers across low-value, medium-value, and high-value categories.
4. **Top 10 Customers by Spending:** Identifies the customers contributing the highest total spending.

### Dashboard Output

The final dashboard was saved at:

`charts/customer_order_dashboard.png`

Additional visualizations were also generated for product category revenue, popular products, and customer analysis.

## 12. Key Business Insights

Based on the analysis, the following business insights were identified:

- The United Kingdom is the largest revenue-generating market.
- The Other product category contributes approximately 57.06% of total revenue.
- WORLD WAR 2 GLIDERS ASSTD DESIGNS is the most popular product based on quantity sold.
- REGENCY CAKESTAND 3 TIER is the leading revenue-generating product.
- Customers are distributed across low-value, medium-value, and high-value spending segments.
- The business generated approximately £17.37 million in total revenue.
- The top 10 customers represent important opportunities for customer retention and relationship management.

### Business Recommendations

Based on these findings, the following recommendations can be considered:

- Introduce loyalty programs and personalized offers to retain high-value customers.
- Develop promotional campaigns for popular products.
- Investigate the Other category to improve product classification.
- Explore opportunities to increase sales in countries outside the United Kingdom.
- Use customer purchasing patterns to create targeted marketing campaigns.
- Monitor product revenue and sales quantities to support inventory planning.

## 13. Project Output Files

The project generates the following output files:

| File | Description |
|---|---|
| `orders.csv` | Combined original transaction dataset |
| `output/cleaned_orders.csv` | Cleaned transaction dataset |
| `output/customer_analysis.csv` | Customer spending and classification results |
| `output/category_analysis.csv` | Product category revenue analysis |
| `output/country_analysis.csv` | Country-wise sales analysis |
| `output/top_products.csv` | Most popular products |
| `output/top_revenue_products.csv` | Highest revenue-generating products |
| `charts/customer_order_dashboard.png` | Final analytical dashboard |

## 14. Conclusion

The Customer Order Analysis project demonstrates how Python can be used to process, clean, and analyze a large online retail transaction dataset.

By applying Python data structures, loops, conditional statements, Pandas, NumPy, and Matplotlib, the project identifies customer purchasing patterns, product performance, category revenue, and country-wise sales trends.

The analysis provides useful business insights that can support customer segmentation, product promotion, revenue optimization, and business planning.

The project also demonstrates the practical application of Python programming concepts in solving real-world business analysis problems.

Overall, this project improved practical knowledge of Python programming, data preprocessing, data analysis, data visualization, and business intelligence.

## 15. Future Enhancements

The project can be extended with the following features:

- Develop interactive dashboards using Power BI or Streamlit.
- Implement customer purchase prediction.
- Perform sales forecasting using machine learning.
- Apply clustering algorithms for advanced customer segmentation.
- Automate report generation.
- Develop product recommendation systems.
- Improve product categorization using advanced text-processing techniques.

---

**Project Title:** Customer Order Analysis  
**Dataset:** Online Retail II  
**Programming Language:** Python  
**Development Environment:** Visual Studio Code  
**Libraries:** Pandas, NumPy, Matplotlib, OpenPyXL

**End of Report**