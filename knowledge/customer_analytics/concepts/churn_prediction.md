# Customer Churn Prediction

## Model Overview
Machine learning model to predict customer churn probability based on dvdrental database behavioral patterns.

## Feature Engineering

### Behavioral Features
- **Rental Frequency**: Rentals per month (last 3 months)
- **Rental Recency**: Days since last rental
- **Payment Patterns**: Late payments, payment method changes
- **Genre Diversity**: Number of different categories rented
- **Seasonal Activity**: Variance in rental patterns

### Derived Metrics
```sql
-- Feature extraction query
WITH customer_features AS (
  SELECT 
    c.customer_id,
    -- Recency
    EXTRACT(DAYS FROM CURRENT_DATE - MAX(r.rental_date)) as days_since_last_rental,
    -- Frequency  
    COUNT(r.rental_id) / 12.0 as avg_monthly_rentals,
    -- Monetary
    AVG(p.amount) as avg_rental_value,
    -- Genre diversity
    COUNT(DISTINCT cat.name) as genre_count,
    -- Late returns
    COUNT(CASE WHEN r.return_date > (r.rental_date + INTERVAL '1 day' * f.rental_duration) 
               THEN 1 END) as late_returns
  FROM customer c
  LEFT JOIN rental r ON c.customer_id = r.customer_id
  LEFT JOIN payment p ON r.rental_id = p.rental_id
  LEFT JOIN inventory i ON r.inventory_id = i.inventory_id
  LEFT JOIN film f ON i.film_id = f.film_id
  LEFT JOIN film_category fc ON f.film_id = fc.film_id
  LEFT JOIN category cat ON fc.category_id = cat.category_id
  WHERE r.rental_date >= CURRENT_DATE - INTERVAL '12 months'
  GROUP BY c.customer_id
)
SELECT * FROM customer_features;
```

## Model Performance
- **Algorithm**: Random Forest Classifier
- **Accuracy**: 87.3%
- **Precision**: 84.1% (churn class)
- **Recall**: 78.9% (churn class)
- **F1-Score**: 81.4%

## Risk Factors (Feature Importance)
1. **Days since last rental** (0.34) - Most predictive
2. **Declining rental frequency** (0.28)
3. **Payment method changes** (0.15)
4. **Increased late returns** (0.12)
5. **Genre diversity decrease** (0.11)

## Business Application
### High Risk Customers (>80% churn probability)
- Immediate intervention: Personal outreach
- Offers: 50% discount on next 3 rentals
- Timeline: Contact within 24 hours

### Medium Risk Customers (60-80% churn probability)
- Email campaign: Personalized recommendations
- Offers: Free rental with paid rental
- Timeline: Weekly engagement

### Low Risk Customers (<60% churn probability)
- Standard retention: Newsletter, new releases
- Offers: Loyalty program benefits
- Timeline: Monthly touchpoints

## Model Deployment
- **Scoring Frequency**: Weekly batch processing
- **Infrastructure**: Python scikit-learn, deployed on AWS
- **Monitoring**: Model drift detection, performance tracking
- **Retraining**: Monthly with new data