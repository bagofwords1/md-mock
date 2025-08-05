# FlixRental Management System (FRMS)

## Product Overview
The FlixRental Management System is our core business application built on top of the dvdrental PostgreSQL database schema. It manages all aspects of our DVD rental operations.

## Core Features

### Customer Management
- Customer registration and profile management
- Rental history tracking
- Payment processing and late fee calculation

### Inventory Management
- DVD catalog management
- Real-time inventory tracking
- Automated reorder notifications

### Store Operations
- Point-of-sale integration
- Staff management and permissions
- Daily operational reporting

### Analytics & Reporting
- Revenue dashboards
- Customer behavior analytics
- Inventory performance metrics

## Database Schema
Based on the standard dvdrental sample database with the following key tables:
- `customer` - Customer information
- `film` - Movie catalog
- `inventory` - Physical DVD inventory
- `rental` - Rental transactions
- `payment` - Payment records
- `staff` - Employee information
- `store` - Store locations

## Technology Stack
- **Database**: PostgreSQL 14
- **Backend**: Python Django
- **Frontend**: React.js
- **Analytics**: Apache Airflow + dbt
- **Monitoring**: Grafana + Prometheus

## Current Version: v2.3.1
Released: 2024-01-15