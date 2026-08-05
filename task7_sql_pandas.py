# N.1.1

import sqlite3

conn = sqlite3.connect('store.db')
cursor = conn.cursor()

cursor.execute("""
    SELECT p.product_name, s.quantity, s.sale_date
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
""")

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()

# N.1.2
import sqlite3

conn = sqlite3.connect('store.db')
cursor = conn.cursor()

cursor.execute("""
    SELECT p.product_name, SUM(s.quantity * p.price) AS total_revenue
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY p.product_name
    ORDER BY total_revenue DESC
""")

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()

# N.1.3
conn = sqlite3.connect('store.db')
cursor = conn.cursor()

cursor.execute("""
    SELECT p.product_name, s.quantity, s.sale_date
    FROM products p
    LEFT JOIN sales s ON p.product_id = s.product_id
""")

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()

# N.1.4
# الفرق بين INNER JOIN وLEFT JOIN:

# INNER JOIN بيعرض بس الصفوف يلي عندها تطابق بالجدولين، فأي منتج ما إله عمليات بيع (زي Headphones) بيختفي تمامًا من النتيجة — وهاد يلي صار بتمرين حساب الإيراد، ما ظهر Headphones إطلاقًا لأنه ما في صف بجدول sales يتطابق معه. أما LEFT JOIN فبيحافظ على كل صفوف الجدول الأساسي (products) بغض النظر إذا في تطابق أو لأ، وبيعوّض الأعمدة الناقصة من الجدول التاني بقيمة NULL — يعني Headphones ظهر بالنتيجة بس عمودي quantity وsale_date طلعوا None، وهيك عرفنا إنه هو المنتج اللي ما انباع.


# N.2.1
conn = sqlite3.connect('store.db')
cursor = conn.cursor()

cursor.execute("""
    SELECT product_name, price FROM products
    WHERE price > (SELECT AVG(price) FROM products)
""")

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()

# N.2.2
conn = sqlite3.connect('store.db')
cursor = conn.cursor()

cursor.execute("""
    SELECT * FROM sales
    WHERE quantity > (SELECT AVG(quantity) FROM sales)
""")

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()

# N.2.3
conn = sqlite3.connect('store.db')
cursor = conn.cursor()

cursor.execute("""
    SELECT product_name FROM products
    WHERE price = (SELECT MAX(price) FROM products)
""")

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()

# N.3.1
conn = sqlite3.connect('store.db')
cursor = conn.cursor()

cursor.execute("""
    SELECT p.product_name,
           SUM(s.quantity * p.price) AS total_revenue,
           RANK() OVER (ORDER BY SUM(s.quantity * p.price) DESC) AS revenue_rank
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY p.product_name
""")

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()

# N.3.2
conn = sqlite3.connect('store.db')
cursor = conn.cursor()

cursor.execute("""
    SELECT city, product_id, quantity, sale_date,
           ROW_NUMBER() OVER (PARTITION BY city ORDER BY quantity DESC) AS rn
    FROM sales
""")

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()

# N.3.3
conn = sqlite3.connect('store.db')
cursor = conn.cursor()

cursor.execute("""
    SELECT sale_date, quantity,
           SUM(quantity) OVER (ORDER BY sale_date) AS running_total
    FROM sales
""")

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()

# N.3.4
# GROUP BY بيلخّص البيانات ويقلل عدد الصفوف (صف واحد لكل مجموعة)، فبنفقد تفاصيل الصفوف الأصلية.
# Window Functions بتحسب القيمة (ترتيب أو مجموع تراكمي) بس بتحافظ على كل صف أصلي كما هو، فعدد الصفوف بالنتيجة النهائية نفس عدد صفوف الجدول الأصلي.

# N.4.1
import pandas as pd
import sqlite3

conn = sqlite3.connect('store.db')
query = """
    SELECT p.product_name, SUM(s.quantity * p.price) AS total_revenue
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY p.product_name
    ORDER BY total_revenue DESC
"""
revenue_df = pd.read_sql_query(query, conn)
conn.close()

print(revenue_df)

# N.4.2
import matplotlib.pyplot as plt

top5 = revenue_df.head(5)

plt.figure(figsize=(8, 5))
plt.bar(top5['product_name'], top5['total_revenue'], color='#0064F0')
plt.title('Top 5 Products by Revenue')
plt.xlabel('Product')
plt.ylabel('Total Revenue')
plt.tight_layout()
plt.savefig('top5_revenue.png')
plt.show()

# N.4.3
conn = sqlite3.connect('store.db')
query2 = """
    SELECT sale_date, quantity,
           SUM(quantity) OVER (ORDER BY sale_date) AS running_total
    FROM sales
"""
running_df = pd.read_sql_query(query2, conn)
conn.close()

plt.figure(figsize=(8, 5))
plt.plot(running_df['sale_date'], running_df['running_total'], marker='o', color='#0064F0')
plt.title('Cumulative Sales Over Time')
plt.xlabel('Date')
plt.ylabel('Running Total Quantity')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('running_total.png')
plt.show()


# Part 5
conn = sqlite3.connect('store.db')
query3 = """
    SELECT s.city, p.product_name,
           SUM(s.quantity * p.price) AS city_revenue,
           RANK() OVER (PARTITION BY s.city ORDER BY SUM(s.quantity * p.price) DESC) AS city_rank
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY s.city, p.product_name
"""
city_df = pd.read_sql_query(query3, conn)
conn.close()

print(city_df)

# رسمة: إيراد كل منتج بكل مدينة
plt.figure(figsize=(9, 5))
for city in city_df['city'].unique():
    subset = city_df[city_df['city'] == city]
    plt.bar(subset['product_name'] + ' (' + city + ')', subset['city_revenue'])

plt.title('Revenue by Product per City')
plt.xticks(rotation=60)
plt.tight_layout()
plt.savefig('revenue_by_city.png')
plt.show()

# Insight
# لاحظنا أن Laptop هو المنتج الأعلى إيرادًا في أكثر من مدينة، مما يدل على أنه المنتج المهيمن على المبيعات بغض النظر عن الموقع الجغرافي.
