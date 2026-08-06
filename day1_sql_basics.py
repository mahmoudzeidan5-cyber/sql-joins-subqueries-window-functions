# N.1.1

import sqlite3
conn = sqlite3.connect('store.db')
cursor = conn.cursor()
print("الاتصال ناجح!")
conn.close()

# N.1.2
# CSV: لازم تحمّل كل الملف بالذاكرة عشان تفلتر أو تبحث بأي معلومة
# SQLite: بتسأل القاعدة عن يلي بدك ياه بس، وبتقدر تربط أكتر من جدول ببعض

# N.2
import sqlite3
import os

if os.path.exists('store.db'):
    os.remove('store.db')
conn = sqlite3.connect('store.db')
cursor = conn.cursor()

# ---------------------------------------------------------
# إنشاء جدول products
# ---------------------------------------------------------
cursor.execute('''
    CREATE TABLE products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT,
        category TEXT,
        price REAL
    )
''')

# ---------------------------------------------------------
# إنشاء جدول sales
# ---------------------------------------------------------
cursor.execute('''
    CREATE TABLE sales (
        sale_id INTEGER PRIMARY KEY,
        product_id INTEGER,
        quantity INTEGER,
        sale_date TEXT,
        city TEXT
    )
''')

# ---------------------------------------------------------
# بيانات المنتجات (12 منتج، فيها تنوع فئات وأسعار)
# ---------------------------------------------------------
products = [
    (1,  'Laptop Pro 14',      'electronics', 899.99),
    (2,  'Wireless Mouse',     'electronics',  19.99),
    (3,  'Mechanical Keyboard','electronics',  74.50),
    (4,  'USB-C Hub',          'electronics',  29.99),
    (5,  'Office Chair',       'furniture',   149.00),
    (6,  'Standing Desk',      'furniture',   349.00),
    (7,  'Desk Lamp',          'furniture',    22.50),
    (8,  'Notebook Set',       'stationery',    5.99),
    (9,  'Ballpoint Pen Pack', 'stationery',    3.49),
    (10, 'Whiteboard Markers', 'stationery',    6.99),
    (11, 'Bluetooth Speaker',  'electronics',  45.00),
    (12, 'Bookshelf',          'furniture',   120.00),
]

cursor.executemany('''
    INSERT INTO products (product_id, product_name, category, price)
    VALUES (?, ?, ?, ?)
''', products)

# ---------------------------------------------------------
# بيانات المبيعات (32 عملية، موزعة على منتجات/تواريخ/مدن مختلفة)
# ---------------------------------------------------------
sales = [
    (1,  1,  2, '2026-01-05', 'Doha'),
    (2,  2,  5, '2026-01-06', 'Doha'),
    (3,  3,  3, '2026-01-07', 'Amman'),
    (4,  4,  4, '2026-01-08', 'Amman'),
    (5,  5,  1, '2026-01-09', 'Dubai'),
    (6,  6,  2, '2026-01-10', 'Dubai'),
    (7,  7,  6, '2026-01-11', 'Doha'),
    (8,  8, 10, '2026-01-12', 'Amman'),
    (9,  9, 15, '2026-01-13', 'Doha'),
    (10, 10, 8, '2026-01-14', 'Cairo'),
    (11, 1,  1, '2026-01-15', 'Cairo'),
    (12, 2,  7, '2026-01-16', 'Dubai'),
    (13, 3,  2, '2026-01-17', 'Doha'),
    (14, 11, 3, '2026-01-18', 'Amman'),
    (15, 12, 1, '2026-01-19', 'Cairo'),
    (16, 5,  2, '2026-01-20', 'Doha'),
    (17, 6,  1, '2026-01-21', 'Dubai'),
    (18, 7,  4, '2026-01-22', 'Amman'),
    (19, 8, 12, '2026-01-23', 'Doha'),
    (20, 9, 20, '2026-01-24', 'Cairo'),
    (21, 10, 5, '2026-01-25', 'Doha'),
    (22, 1,  3, '2026-01-26', 'Dubai'),
    (23, 4,  6, '2026-01-27', 'Amman'),
    (24, 2,  9, '2026-01-28', 'Doha'),
    (25, 3,  1, '2026-01-29', 'Cairo'),
    (26, 11, 4, '2026-01-30', 'Doha'),
    (27, 12, 2, '2026-01-31', 'Dubai'),
    (28, 6,  3, '2026-02-01', 'Amman'),
    (29, 7,  5, '2026-02-02', 'Doha'),
    (30, 9, 11, '2026-02-03', 'Cairo'),
    (31, 5,  2, '2026-02-04', 'Doha'),
    (32, 1,  1, '2026-02-05', 'Amman'),
]

cursor.executemany('''
    INSERT INTO sales (sale_id, product_id, quantity, sale_date, city)
    VALUES (?, ?, ?, ?, ?)
''', sales)

# لازم commit عشان البيانات تنحفظ فعلياً بالملف
conn.commit()

print(f"تم إدخال {len(products)} منتج و {len(sales)} عملية بيع.")

conn.close()


