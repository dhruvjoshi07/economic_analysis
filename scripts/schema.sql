CREATE TABLE customers (
  customer_id INT PRIMARY KEY,
  country TEXT
);

CREATE TABLE orders (
  invoice_no TEXT PRIMARY KEY,
  invoice_date TIMESTAMP,
  customer_id INT
);

CREATE TABLE order_items (
  id SERIAL PRIMARY KEY,
  invoice_no TEXT,
  product_description TEXT,
  quantity INT,
  unit_price NUMERIC,
  total_amount NUMERIC
);
