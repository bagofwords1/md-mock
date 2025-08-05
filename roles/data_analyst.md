# Data Analyst Role

## Overview
Data Analysts at FlixRental are responsible for extracting insights from our dvdrental database to drive business decisions and optimize operations.

## Key Responsibilities

### Daily Tasks
- Monitor KPI dashboards and alert on anomalies
- Generate daily operational reports
- Analyze customer rental patterns
- Track inventory performance metrics

### Weekly Tasks
- Customer cohort analysis
- Revenue trend analysis
- Inventory optimization recommendations
- Store performance comparisons

### Monthly Tasks
- Customer lifetime value analysis
- Seasonal trend forecasting
- New release performance evaluation
- Churn analysis and prevention strategies

## Required Skills
- **SQL Proficiency**: Advanced querying, window functions, CTEs
- **Python/R**: Statistical analysis and data manipulation
- **Visualization**: Tableau, Power BI, or similar tools
- **Statistics**: Understanding of descriptive and inferential statistics
- **Business Acumen**: Knowledge of rental industry metrics

## Key Metrics Owned
- Customer acquisition cost (CAC)
- Customer lifetime value (CLV)
- Inventory turnover rates
- Store performance metrics
- Revenue forecasting accuracy

## Common Queries
```sql
-- Customer rental frequency
SELECT customer_id, COUNT(*) as rental_count
FROM rental 
WHERE rental_date >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY customer_id;

-- Top performing films
SELECT f.title, COUNT(r.rental_id) as rental_count
FROM film f
JOIN inventory i ON f.film_id = i.film_id
JOIN rental r ON i.inventory_id = r.inventory_id
GROUP BY f.title
ORDER BY rental_count DESC
LIMIT 10;
```

## Tools & Access
- Read access to production dvdrental database
- Tableau/Power BI licenses
- Python/R development environment
- Jupyter notebooks for ad-hoc analysis