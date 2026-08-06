import sqlite3

conn = sqlite3.connect('store.db')
cursor = conn.cursor()

# N.3
# ---------------------------------------------------------
# 1. كل المنتجات
# ---------------------------------------------------------
cursor.execute("SELECT * FROM products")
print("--- كل المنتجات ---")
for row in cursor.fetchall():
    print(row)

# ---------------------------------------------------------
# 2. اسم وسعر المنتجات يلي سعرها أكبر من 50
# ---------------------------------------------------------
cursor.execute("SELECT product_name, price FROM products WHERE price > 50")
print("\n--- منتجات سعرها أكبر من 50 ---")
for row in cursor.fetchall():
    print(row)

# ---------------------------------------------------------
# 3. عمليات البيع بمدينة "Doha"، مرتبة حسب التاريخ تصاعدياً
# ---------------------------------------------------------
cursor.execute("SELECT * FROM sales WHERE city = 'Doha' ORDER BY sale_date ASC")
print("\n--- عمليات البيع بالدوحة (مرتبة بالتاريخ) ---")
for row in cursor.fetchall():
    print(row)

# ---------------------------------------------------------
# 4. منتجات فئتها electronics وسعرها أقل من 100
# ---------------------------------------------------------
cursor.execute("SELECT * FROM products WHERE category = 'electronics' AND price < 100")
print("\n--- منتجات إلكترونية أقل من 100 ---")
for row in cursor.fetchall():
    print(row)

# ---------------------------------------------------------
# 5. أعلى 5 عمليات بيع من ناحية الكمية
# ---------------------------------------------------------
cursor.execute("SELECT * FROM sales ORDER BY quantity DESC LIMIT 5")
print("\n--- أعلى 5 عمليات بيع بالكمية ---")
for row in cursor.fetchall():
    print(row)


# N.4
# ---------------------------------------------------------
# 1. إجمالي الكمية المباعة لكل منتج
# ---------------------------------------------------------
cursor.execute('''
    SELECT product_id, SUM(quantity) AS total_qty
    FROM sales
    GROUP BY product_id
''')
print("\n--- إجمالي الكمية المباعة لكل منتج ---")
for row in cursor.fetchall():
    print(row)

# ---------------------------------------------------------
# 2. عدد عمليات البيع بكل مدينة
# ---------------------------------------------------------
cursor.execute('''
    SELECT city, COUNT(*) AS num_sales
    FROM sales
    GROUP BY city
''')
print("\n--- عدد عمليات البيع بكل مدينة ---")
for row in cursor.fetchall():
    print(row)

# ---------------------------------------------------------
# 3. متوسط سعر المنتجات بكل فئة
# ---------------------------------------------------------
cursor.execute('''
    SELECT category, AVG(price) AS avg_price
    FROM products
    GROUP BY category
''')
print("\n--- متوسط سعر المنتجات بكل فئة ---")
for row in cursor.fetchall():
    print(row)

# ---------------------------------------------------------
# 4. المدينة يلي فيها أكبر عدد عمليات بيع
# ---------------------------------------------------------
cursor.execute('''
    SELECT city, COUNT(*) AS num_sales
    FROM sales
    GROUP BY city
    ORDER BY num_sales DESC
    LIMIT 1
''')
print("\n--- المدينة الأكثر عمليات بيع ---")
for row in cursor.fetchall():
    print(row)


# N.5
# ---------------------------------------------------------
# Q1: أكثر 3 منتجات مبيعاً (من ناحية الكمية الإجمالية)
# ---------------------------------------------------------
cursor.execute('''
    SELECT p.product_name, SUM(s.quantity) AS total_qty
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY s.product_id
    ORDER BY total_qty DESC
    LIMIT 3
''')
print("\n--- Q1: أكثر 3 منتجات مبيعاً ---")
for row in cursor.fetchall():
    print(row)

# ---------------------------------------------------------
# Q2: إجمالي الإيراد (كمية × سعر) لكل منتج
# ---------------------------------------------------------
cursor.execute('''
    SELECT p.product_name, SUM(s.quantity * p.price) AS total_revenue
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY s.product_id
    ORDER BY total_revenue DESC
''')
print("\n--- Q2: إجمالي الإيراد لكل منتج ---")
for row in cursor.fetchall():
    print(row)

# ---------------------------------------------------------
# Q3: المدينة الأعلى بإجمالي الكمية المباعة
# ---------------------------------------------------------
cursor.execute('''
    SELECT city, SUM(quantity) AS total_qty
    FROM sales
    GROUP BY city
    ORDER BY total_qty DESC
    LIMIT 1
''')
print("\n--- Q3: المدينة الأعلى بإجمالي الكمية ---")
for row in cursor.fetchall():
    print(row)

# ---------------------------------------------------------
# Q4: الفئة الأكثر تحقيقاً للمبيعات (من ناحية عدد العمليات)
# ---------------------------------------------------------
cursor.execute('''
    SELECT p.category, COUNT(*) AS num_transactions
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY p.category
    ORDER BY num_transactions DESC
    LIMIT 1
''')
print("\n--- Q4: الفئة الأكثر عمليات بيع ---")
for row in cursor.fetchall():
    print(row)

# ---------------------------------------------------------
# Q5: متوسط الكمية المباعة بكل عملية بيع (على كل الجدول، بدون GROUP BY)
# ---------------------------------------------------------
cursor.execute('''
    SELECT AVG(quantity) AS avg_quantity
    FROM sales
''')
print("\n--- Q5: متوسط الكمية بكل عملية بيع ---")
for row in cursor.fetchall():
    print(row)

# آخر شي بالملف كامل - إغلاق الاتصال
conn.close()

# ---------------------------------------------------------
# فقرة التلخيص (3-4 جمل لمدير المتجر)
# ---------------------------------------------------------
"""
فقرة التلخيص:
أكثر منتج مبيعاً بالكمية هو Ballpoint Pen Pack بـ 46 قطعة، بينما أعلى منتج
بالإيراد هو Laptop Pro 14 رغم إنو باع كمية أقل بكثير - يعني الكمية العالية
مش دايماً بتعني ربح أعلى. الدوحة هي أقوى سوق عندنا سواء بعدد العمليات (12)
أو بإجمالي الكمية المباعة (69 قطعة). فئة الإلكترونيات هي الأكثر نشاطاً من
ناحية عدد عمليات البيع (14 عملية)، بينما القرطاسية تبيع كميات أكبر رغم
سعرها المنخفض.
"""