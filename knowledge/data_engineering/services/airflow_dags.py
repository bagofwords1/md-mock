"""
FlixRental Data Pipeline DAGs
Apache Airflow workflow definitions for DVD rental analytics
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.postgres_operator import PostgresOperator
from airflow.operators.python_operator import PythonOperator
from airflow.operators.email_operator import EmailOperator

# Default arguments for all DAGs
default_args = {
    'owner': 'data-engineering',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': True,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
    'email': ['data-team@flixrental.com']
}

# Daily Analytics Pipeline
daily_analytics_dag = DAG(
    'daily_analytics_pipeline',
    default_args=default_args,
    description='Daily analytics and reporting pipeline',
    schedule_interval='0 6 * * *',  # 6 AM daily
    catchup=False,
    tags=['analytics', 'daily', 'reporting']
)

# Data quality checks
data_quality_check = PostgresOperator(
    task_id='data_quality_check',
    postgres_conn_id='dvdrental_prod',
    sql='''
    -- Check for data completeness
    SELECT 
        COUNT(CASE WHEN customer_id IS NULL THEN 1 END) as missing_customers,
        COUNT(CASE WHEN rental_date IS NULL THEN 1 END) as missing_dates,
        COUNT(CASE WHEN amount IS NULL THEN 1 END) as missing_amounts
    FROM rental r
    LEFT JOIN payment p ON r.rental_id = p.rental_id
    WHERE r.rental_date >= CURRENT_DATE - INTERVAL '1 day';
    ''',
    dag=daily_analytics_dag
)

# Daily KPI calculation
calculate_daily_kpis = PostgresOperator(
    task_id='calculate_daily_kpis',
    postgres_conn_id='dvdrental_prod',
    sql='''
    INSERT INTO daily_kpis (
        report_date, total_revenue, new_customers, 
        total_rentals, avg_rental_value
    )
    SELECT 
        CURRENT_DATE - INTERVAL '1 day' as report_date,
        SUM(p.amount) as total_revenue,
        COUNT(DISTINCT CASE WHEN c.create_date::date = CURRENT_DATE - INTERVAL '1 day' 
                            THEN c.customer_id END) as new_customers,
        COUNT(r.rental_id) as total_rentals,
        AVG(p.amount) as avg_rental_value
    FROM rental r
    JOIN payment p ON r.rental_id = p.rental_id
    JOIN customer c ON r.customer_id = c.customer_id
    WHERE r.rental_date::date = CURRENT_DATE - INTERVAL '1 day';
    ''',
    dag=daily_analytics_dag
)

# Customer segmentation update
def update_customer_segments():
    """Python function to update customer segments"""
    import psycopg2
    
    # Connect to database and run segmentation logic
    conn = psycopg2.connect(
        host="localhost",
        database="dvdrental",
        user="analytics_user",
        password="password"
    )
    
    # Segmentation logic here
    print("Customer segments updated successfully")

segment_customers = PythonOperator(
    task_id='update_customer_segments',
    python_callable=update_customer_segments,
    dag=daily_analytics_dag
)

# Send daily report
send_daily_report = EmailOperator(
    task_id='send_daily_report',
    to=['management@flixrental.com'],
    subject='FlixRental Daily Analytics Report - {{ ds }}',
    html_content='''
    <h2>Daily Analytics Report</h2>
    <p>Date: {{ ds }}</p>
    <p>Please check the dashboard for detailed metrics.</p>
    <p>Data Quality: {{ ti.xcom_pull(task_ids='data_quality_check') }}</p>
    ''',
    dag=daily_analytics_dag
)

# Define task dependencies
data_quality_check >> calculate_daily_kpis >> segment_customers >> send_daily_report

# Inventory Management Pipeline
inventory_dag = DAG(
    'inventory_management',
    default_args=default_args,
    description='Inventory tracking and alerts',
    schedule_interval='0 */4 * * *',  # Every 4 hours
    catchup=False,
    tags=['inventory', 'operations']
)

# Check low stock items
check_low_stock = PostgresOperator(
    task_id='check_low_stock',
    postgres_conn_id='dvdrental_prod',
    sql='''
    CREATE TEMP TABLE low_stock_alerts AS
    SELECT 
        f.title,
        s.store_id,
        COUNT(i.inventory_id) as available_copies
    FROM film f
    JOIN inventory i ON f.film_id = i.film_id
    JOIN store s ON i.store_id = s.store_id
    LEFT JOIN rental r ON i.inventory_id = r.inventory_id 
        AND r.return_date IS NULL
    WHERE r.rental_id IS NULL  -- Available for rent
    GROUP BY f.title, s.store_id
    HAVING COUNT(i.inventory_id) <= 2;
    ''',
    dag=inventory_dag
)