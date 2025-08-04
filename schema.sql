-- Table: customers
CREATE TABLE customers (
  customer_id TEXT PRIMARY KEY,
  signup_date DATE NOT NULL,
  age_group TEXT,
  gender TEXT,
  region TEXT,
  acquisition_channel TEXT,
  is_repeat_customer BOOLEAN
);

-- Table: campaign_metadata
CREATE TABLE campaign_metadata (
  campaign_name TEXT PRIMARY KEY,
  platform TEXT NOT NULL,
  start_date DATE NOT NULL,
  end_date DATE NOT NULL,
  target_audience TEXT,
  creative_type TEXT
);

-- Table: ad_spend
CREATE TABLE ad_spend (
  date DATE NOT NULL,
  platform TEXT NOT NULL,
  campaign_name TEXT NOT NULL,
  spend_usd NUMERIC(10, 2) NOT NULL,
  impressions INTEGER,
  clicks INTEGER,
  cpc_usd NUMERIC(10, 2),
  FOREIGN KEY (campaign_name) REFERENCES campaign_metadata(campaign_name)
);

-- Table: customer_acquisition
CREATE TABLE customer_acquisition (
  date DATE NOT NULL,
  platform TEXT NOT NULL,
  campaign_name TEXT NOT NULL,
  new_customers INTEGER NOT NULL,
  total_spend_usd NUMERIC(10, 2),
  cac_usd NUMERIC(10, 2),
  FOREIGN KEY (campaign_name) REFERENCES campaign_metadata(campaign_name)
);

-- Table: orders
CREATE TABLE orders (
  order_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL,
  order_date DATE NOT NULL,
  acquisition_channel TEXT,
  campaign_name TEXT,
  revenue NUMERIC(10, 2) NOT NULL,
  FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
  FOREIGN KEY (campaign_name) REFERENCES campaign_metadata(campaign_name)
);

-- Table: attribution_log
CREATE TABLE attribution_log (
  customer_id TEXT PRIMARY KEY,
  first_touch_channel TEXT,
  campaign_name TEXT,
  conversion_date DATE,
  FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
  FOREIGN KEY (campaign_name) REFERENCES campaign_metadata(campaign_name)
);

-- Table: product_catalog (optional, for future expansion)
CREATE TABLE product_catalog (
  product_id TEXT PRIMARY KEY,
  name TEXT,
  category TEXT,
  price NUMERIC(10, 2),
  margin NUMERIC(5, 2)
);

-- Table: order_items (optional, for future expansion)
CREATE TABLE order_items (
  order_id TEXT NOT NULL,
  product_id TEXT NOT NULL,
  quantity INTEGER,
  unit_price NUMERIC(10, 2),
  PRIMARY KEY (order_id, product_id),
  FOREIGN KEY (order_id) REFERENCES orders(order_id),
  FOREIGN KEY (product_id) REFERENCES product_catalog(product_id)
);
