import sqlite3
import random

conn = sqlite3.connect('gaming_gear_shop.db')
cursor = conn.cursor()

# =========================
# Categories
# =========================
categories = [
    ('Mouse',),
    ('Keyboard',),
    ('Headset',),
    ('Microphone',),
    ('Mousepad',),
    ('Monitor',),
    ('Gaming Chair',),
    ('Webcam',),
    ('Speaker',),
    ('Controller',)
]

cursor.executemany("""
INSERT INTO categories (category_name)
VALUES (?)
""", categories)

# =========================
# Brands
# =========================
brands = [
    ('Logitech',),
    ('Razer',),
    ('SteelSeries',),
    ('HyperX',),
    ('Corsair',),
    ('Asus',),
    ('MSI',),
    ('Redragon',),
    ('Fantech',),
    ('Glorious',)
]

cursor.executemany("""
INSERT INTO brands (brand_name)
VALUES (?)
""", brands)

# =========================
# Suppliers
# =========================
suppliers = [
    ('Gaming Supply A', '0811111111'),
    ('Gaming Supply B', '0822222222'),
    ('Gaming Supply C', '0833333333'),
    ('Gaming Supply D', '0844444444'),
    ('Gaming Supply E', '0855555555'),
    ('Gaming Supply F', '0866666666'),
    ('Gaming Supply G', '0877777777'),
    ('Gaming Supply H', '0888888888'),
    ('Gaming Supply I', '0899999999'),
    ('Gaming Supply J', '0800000000')
]

cursor.executemany("""
INSERT INTO suppliers (supplier_name, supplier_phone)
VALUES (?, ?)
""", suppliers)

# =========================
# Products (20 records)
# =========================
products = [

(
    'Logitech G Pro X',
    4590,
    12,
    'Gaming Mouse',
    '/static/images/20250619155423_61792_66_1.jpg',
    1,
    1,
    1
),

(
    'Razer Viper Mini',
    1990,
    20,
    'Gaming Mouse',
    '/static/images/2020031817414137565_1.jpg',
    1,
    2,
    1
),

(
    'HyperX Alloy FPS',
    3290,
    15,
    'Mechanical Keyboard',
    '/static/images/2018103114572032061_1.jpg',
    2,
    3,
    2
),

(
    'Corsair K70 RGB',
    4990,
    10,
    'RGB Mechanical Keyboard',
    '/static/images/2023102608515563228_1.jpg',
    2,
    4,
    2
),

(
    'SteelSeries Arctis 7',
    5590,
    8,
    'Wireless Gaming Headset',
    '/static/images/2024121011390972795_1.jpg',
    3,
    5,
    3
),

(
    'HyperX Cloud III',
    3990,
    11,
    'Comfort Gaming Headset',
    '/static/images/2023060215264860060_1.jpg',
    3,
    3,
    3
),

(
    'Blue Yeti Mic',
    4590,
    5,
    'USB Streaming Microphone',
    '/static/images/BLUE-BlackoutBlueYetiUSBMicrophone-MKP1374135-1.jpg',
    4,
    6,
    4
),

(
    'Fantech Mousepad',
    590,
    30,
    'Large RGB Mousepad',
    '/static/images/fantech mousepad.jpg',
    5,
    7,
    5
),

(
    'MSI Gaming Monitor',
    8990,
    6,
    '144Hz Gaming Monitor',
    '/static/images/MSI-MONITOR-Optix-G24C4-VA-144Hz-1Ms-1-square_medium.jpg',
    6,
    8,
    6
),

(
    'DXRacer Chair',
    12900,
    4,
    'Gaming Chair',
    '/static/images/FORMULA-L-D23-FBCFBB-N-X1-001.jpg',
    7,
    9,
    7
)

]

cursor.executemany("""
INSERT INTO products (
    product_name,
    product_price,
    product_stock,
    product_description,
    product_image_url,
    category_id,
    brand_id,
    supplier_id
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", products)

# =========================
# Orders
# =========================
orders = []

for i in range(10):
    orders.append((
        '2026-05-08',
        random.randint(1000, 30000)
    ))

cursor.executemany("""
INSERT INTO orders (
    order_date,
    order_total
)
VALUES (?, ?)
""", orders)

# =========================
# Order Items
# =========================
order_items = []

for i in range(20):
    order_items.append((
        random.randint(1, 10),
        random.randint(1, 20),
        random.randint(1, 5)
    ))

cursor.executemany("""
INSERT INTO order_items (
    order_id,
    product_id,
    quantity
)
VALUES (?, ?, ?)
""", order_items)

conn.commit()
conn.close()

print("Mock data inserted successfully!")