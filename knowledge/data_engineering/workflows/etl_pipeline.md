# ETL Pipeline Documentation

## Overview
Extract, Transform, Load processes for FlixRental's dvdrental database and downstream analytics systems.

## Daily ETL Jobs

### 1. POS System Integration
- **Source**: Store point-of-sale systems
- **Target**: dvdrental.rental, dvdrental.payment tables
- **Schedule**: Every 15 minutes
- **Volume**: ~500 transactions/hour peak

### 2. Customer Data Sync
- **Source**: Website registrations, in-store sign-ups
- **Target**: dvdrental.customer, dvdrental.address tables
- **Schedule**: Hourly
- **Validation**: Email format, address verification

### 3. Inventory Updates
- **Source**: Warehouse management system
- **Target**: dvdrental.inventory, dvdrental.film tables  
- **Schedule**: Daily at 2 AM
- **Process**: New releases, damaged item flagging

## Data Quality Checks
```sql
-- Daily data validation
SELECT 
  'rental_completeness' as check_name,
  COUNT(*) as total_records,
  COUNT(CASE WHEN return_date IS NULL AND rental_date < CURRENT_DATE - INTERVAL '30 days' 
             THEN 1 END) as suspect_records
FROM rental
WHERE rental_date >= CURRENT_DATE - INTERVAL '1 day';
```

## Error Handling
- **Data validation failures**: Quarantine and alert
- **Source system downtime**: Use cached data with alerts
- **Target system issues**: Retry with exponential backoff

## Performance Metrics
- **Success Rate**: >99.5% for all pipelines
- **Latency**: <5 minutes for real-time feeds
- **Data Freshness**: <1 hour for analytics tables