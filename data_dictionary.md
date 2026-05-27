# 📖 Data Dictionary — Delivery Dataset

**Dataset:** `raw_data.csv`  
**Records:** 75  
**Last Updated:** 2024-03-31  
**Created By:** _(Intern Name)_

---

## 📋 Column Definitions

| # | Column Name         | Data Type | Description                                      | Example Value       | Business Relevance                                      |
|---|---------------------|-----------|--------------------------------------------------|---------------------|---------------------------------------------------------|
| 1 | `order_id`          | String    | Unique identifier for each delivery order        | ORD-1001            | Primary key; used to track and join order records       |
| 2 | `customer_name`     | String    | Full name of the customer who placed the order   | Priya Sharma        | Used for customer segmentation and CRM                  |
| 3 | `customer_phone`    | String    | Customer contact number                          | 9876543210          | Used for delivery confirmation and communication        |
| 4 | `order_date`        | Date      | Date when the order was placed (YYYY-MM-DD)      | 2024-01-15          | Used for trend analysis, seasonality, and reporting     |
| 5 | `city`              | String    | City where the order was delivered               | Mumbai              | Helps analyze delivery performance by geography         |
| 6 | `product_category`  | String    | Category of the delivered product                | Electronics         | Drives inventory and demand forecasting                 |
| 7 | `order_value_inr`   | Float     | Total value of the order in Indian Rupees        | 1250.00             | Used for revenue analysis and customer lifetime value   |
| 8 | `delivery_status`   | String    | Current status of the delivery                   | Delivered           | Key metric for operational performance                  |
| 9 | `delivery_time_mins`| Integer   | Time taken (minutes) from dispatch to delivery   | 45                  | Core KPI for logistics efficiency                       |
| 10| `delivery_partner`  | String    | Name of the delivery partner / agent             | Rajesh Kumar        | Used for partner performance evaluation                 |
| 11| `rating`            | Float     | Customer rating for the delivery (1.0 – 5.0)    | 4.2                 | Measures customer satisfaction and service quality      |
| 12| `is_returned`       | Boolean   | Whether the order was returned (True/False)      | False               | Used for return rate analysis and quality control       |

---

## 📌 Value Categories

### `delivery_status`
| Value       | Meaning                          |
|-------------|----------------------------------|
| Delivered   | Order successfully delivered     |
| Pending     | Order not yet dispatched         |
| In Transit  | Order currently out for delivery |
| Failed      | Delivery attempt failed          |
| Returned    | Customer returned the order      |

### `product_category`
| Value         |
|---------------|
| Electronics   |
| Clothing      |
| Groceries     |
| Books         |
| Home & Kitchen|
| Beauty        |
| Sports        |

---

## ⚠️ Known Data Quality Issues

| Column              | Issue Type        | Details                                         |
|---------------------|-------------------|-------------------------------------------------|
| `delivery_time_mins`| Missing Values    | ~8% null values; imputed with median            |
| `rating`            | Missing Values    | ~12% null values; imputed with mean             |
| `order_date`        | Format Mismatch   | Mixed DD-MM-YYYY and YYYY-MM-DD formats         |
| `order_id`          | Duplicates        | 3 duplicate records found and removed           |
| `city`              | Casing Issue      | "mumbai" vs "Mumbai" — standardized to title case |
| `delivery_time_mins`| Outliers          | Values > 300 mins flagged and capped            |

---

## 🔧 Transformations Applied (in `data_cleaning.py`)

- Standardized `order_date` to `YYYY-MM-DD`
- Converted `city` to Title Case
- Imputed `delivery_time_mins` nulls with **median**
- Imputed `rating` nulls with **mean**
- Removed 3 duplicate `order_id` rows
- Capped `delivery_time_mins` outliers at 180 mins
- Engineered new column: `is_late` (True if delivery_time_mins > 60)
