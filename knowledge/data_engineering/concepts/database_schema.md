# DVDRental Database Schema

## Core Entity Relationships

### Customer Domain
```sql
-- Primary customer information
customer (customer_id, store_id, first_name, last_name, email, address_id, active, create_date, last_update)

-- Geographic information
address (address_id, address, address2, district, city_id, postal_code, phone, last_update)
city (city_id, city, country_id, last_update)
country (country_id, country, last_update)
```

### Inventory Domain
```sql
-- Film catalog
film (film_id, title, description, release_year, language_id, rental_duration, rental_rate, length, replacement_cost, rating, special_features, last_update)

-- Categories and relationships
category (category_id, name, last_update)
film_category (film_id, category_id, last_update)
film_actor (actor_id, film_id, last_update)
actor (actor_id, first_name, last_name, last_update)

-- Physical inventory
inventory (inventory_id, film_id, store_id, last_update)
```

### Transaction Domain
```sql
-- Rental transactions
rental (rental_id, rental_date, inventory_id, customer_id, return_date, staff_id, last_update)

-- Payment processing
payment (payment_id, customer_id, staff_id, rental_id, amount, payment_date)
```

### Operational Domain
```sql
-- Store and staff
store (store_id, manager_staff_id, address_id, last_update)
staff (staff_id, first_name, last_name, address_id, email, store_id, active, username, password, last_update, picture)
```

## Key Business Rules

### Rental Rules
- Standard rental duration: 3-7 days (varies by film)
- Late fees: $1.00 per day after due date
- Maximum active rentals per customer: 10

### Inventory Rules
- Each film can have multiple physical copies (inventory items)
- Inventory items are store-specific
- Damaged items marked as unavailable

### Data Integrity Constraints
- Customer must have valid address
- Rental must reference valid inventory item
- Payment must reference valid rental
- Staff must be assigned to specific store

## Performance Considerations

### Indexes
```sql
-- Critical indexes for performance
CREATE INDEX idx_rental_customer_id ON rental(customer_id);
CREATE INDEX idx_rental_return_date ON rental(return_date);
CREATE INDEX idx_payment_customer_id ON payment(customer_id);
CREATE INDEX idx_inventory_film_id ON inventory(film_id);
```

### Partitioning Strategy
- Rental table partitioned by rental_date (monthly)
- Payment table partitioned by payment_date (monthly)
- Archive older partitions to reduce query load

## Data Warehouse Extensions
Additional tables for analytics:
- `fact_rentals` - Denormalized rental facts
- `dim_date` - Date dimension table
- `customer_segments` - Precomputed customer segments