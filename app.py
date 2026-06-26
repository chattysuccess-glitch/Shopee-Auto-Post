from database import create_database
from feed_reader import load_products

print("สร้างฐานข้อมูล...")
create_database()

print("อ่านไฟล์สินค้า...")
products = load_products()

print(products.head())