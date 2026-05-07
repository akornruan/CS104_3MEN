import sqlite3

conn = sqlite3.connect('gaming_gear_shop.db')
cursor = conn.cursor()

# เปิดใช้งาน Foreign Key
cursor.execute("PRAGMA foreign_keys = ON")

# =========================
# TABLE: categories
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT NOT NULL
)
""")

# =========================
# TABLE: brands
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS brands (
    brand_id INTEGER PRIMARY KEY AUTOINCREMENT,
    brand_name TEXT NOT NULL
)
""")

# =========================
# TABLE: suppliers
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,
    supplier_name TEXT NOT NULL,
    supplier_phone TEXT
)
""")

# =========================
# TABLE: products
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    product_price REAL NOT NULL,
    product_stock INTEGER NOT NULL,
    product_description TEXT,
    product_image_url TEXT,
    category_id INTEGER,
    brand_id INTEGER,
    supplier_id INTEGER,

    FOREIGN KEY(category_id) REFERENCES categories(category_id),
    FOREIGN KEY(brand_id) REFERENCES brands(brand_id),
    FOREIGN KEY(supplier_id) REFERENCES suppliers(supplier_id)
)
""")

# =========================
# TABLE: orders
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_date TEXT,
    order_total REAL
)
""")

# =========================
# TABLE: order_items
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS order_items (
    order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,

    FOREIGN KEY(order_id) REFERENCES orders(order_id),
    FOREIGN KEY(product_id) REFERENCES products(product_id)
)
""")

conn.commit()
conn.close()

print("Database and tables created successfully!")