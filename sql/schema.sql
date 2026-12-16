CREATE TABLE sales (
    sale_id TEXT PRIMARY KEY,
    sale_date TEXT NOT NULL,
    product TEXT NOT NULL,
    category TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price REAL NOT NULL CHECK (unit_price >= 0),
    discount_pct REAL NOT NULL CHECK (discount_pct BETWEEN 0 AND 1),
    payment_method TEXT NOT NULL,
    region TEXT NOT NULL
);
