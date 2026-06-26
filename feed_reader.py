import pandas as pd
from config import PRODUCT_FILE


def load_products():
    """อ่านไฟล์ CSV ของ Shopee"""

    df = pd.read_csv(PRODUCT_FILE)

    print(f"โหลดสินค้าได้ {len(df)} รายการ")

    print("\nชื่อคอลัมน์ทั้งหมด")
    print(df.columns.tolist())

    return df