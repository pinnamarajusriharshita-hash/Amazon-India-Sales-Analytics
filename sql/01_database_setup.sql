CREATE DATABASE amazon_india_analytics;

USE amazon_india_analytics;
CREATE TABLE fact_sales (
    order_id VARCHAR(50),
    order_date DATE,
    status VARCHAR(100),
    fulfilment VARCHAR(50),
    sales_channel VARCHAR(50),
    ship_service_level VARCHAR(50),
    style VARCHAR(100),
    sku VARCHAR(100),
    category VARCHAR(100),
    size VARCHAR(30),
    asin VARCHAR(50),
    courier_status VARCHAR(50),
    qty INT,
    currency VARCHAR(10),
    amount DECIMAL(12,2),
    ship_city VARCHAR(150),
    ship_state VARCHAR(100),
    b2b BOOLEAN
);