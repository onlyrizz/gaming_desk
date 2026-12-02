import numpy as np
import pandas as pd

np.random.seed(101)

products = [
    ("Keychron Q1 Pro QMK/VIA Wireless Mechanical Keyboard", 8950.00, "Keyboards"),
    ("RK ROYAL KLUDGE RK84 75% Triple Mode Mechanical Keyboard", 2690.00, "Keyboards"),
    ("Logitech G Pro X Superlight 2 Wireless Gaming Mouse", 7290.00, "Mice"),
    ("Pulsar X2V2 Wireless Gaming Mouse Lightweight", 4890.00, "Mice"),
    ("SteelSeries QcK Heavy XL Cloth Gaming Mousepad", 1450.00, "Desk Mats"),
    ("Grovemade Felt Desk Mat Charcoal Large", 4350.00, "Desk Mats"),
    ("BenQ ScreenBar Halo LED Monitor Light Bar with Wireless Controller", 8490.00, "Lighting"),
    ("Quntis Computer Monitor Lamp Bar Auto-Dimming", 1590.00, "Lighting"),
    ("HyperX Cloud III Wireless Gaming Headset", 5990.00, "Audio"),
    ("Moondrop Blessing 3 1DD+4BA In-Ear Monitors IEM", 14950.00, "Audio"),
    ("FIFINE AmpliGame AM8 USB/XLR Dynamic Podcast Microphone", 2590.00, "Audio"),
    ("Elgato Stream Deck MK.2 15-Key Controller", 7450.00, "Controllers"),
    ("8BitDo Pro 2 Bluetooth Wireless Gamepad", 2150.00, "Controllers"),
    ("NB North Bayou F80 Dual Monitor Desk Mount Arm", 1650.00, "Mounts & Stands"),
    ("Ugreen Nexode 100W 4-Port GaN Fast Charger", 2290.00, "Power & Hubs"),
    ("Baseus 11-in-1 USB-C Docking Station Hub", 2450.00, "Power & Hubs"),
    ("Govee Glide RGBIC LED Wall Light Bars Kit", 3890.00, "Lighting"),
    ("Divoom Ditoo Retro Pixel Art Smart Speaker", 4490.00, "Desk Decor"),
    ("Custom PBT Cherry Profile Keycap Set 136 Keys", 1290.00, "Keycaps"),
    ("Krytox 205g0 Mechanical Keyboard Switch Lube Kit", 650.00, "Keyboard Mods"),
]

bundles = [
    [
        "Keychron Q1 Pro QMK/VIA Wireless Mechanical Keyboard",
        "Custom PBT Cherry Profile Keycap Set 136 Keys",
        "Krytox 205g0 Mechanical Keyboard Switch Lube Kit",
    ],
    [
        "Logitech G Pro X Superlight 2 Wireless Gaming Mouse",
        "SteelSeries QcK Heavy XL Cloth Gaming Mousepad",
        "HyperX Cloud III Wireless Gaming Headset",
    ],
    [
        "BenQ ScreenBar Halo LED Monitor Light Bar with Wireless Controller",
        "Grovemade Felt Desk Mat Charcoal Large",
    ],
    [
        "FIFINE AmpliGame AM8 USB/XLR Dynamic Podcast Microphone",
        "Elgato Stream Deck MK.2 15-Key Controller",
    ],
    [
        "Ugreen Nexode 100W 4-Port GaN Fast Charger",
        "Baseus 11-in-1 USB-C Docking Station Hub",
    ],
    [
        "RK ROYAL KLUDGE RK84 75% Triple Mode Mechanical Keyboard",
        "8BitDo Pro 2 Bluetooth Wireless Gamepad",
    ],
]

platforms = ["Shopee", "Lazada", "Amazon"]
payment_methods = ["GCash", "Maya", "Credit Card", "COD", "Bank Transfer"]
regions = [
    "Metro Manila",
    "Calabarzon",
    "Central Luzon",
    "Cebu",
    "Davao",
    "Pampanga",
]

categories_map = {name: cat for name, _, cat in products}
price_map = {name: price for name, price, _ in products}
all_names = [name for name, _, _ in products]

rows = []
num_orders = 450

for i in range(1, num_orders + 1):
    order_id = f"ORD-{30000 + i}"
    order_date = pd.Timestamp("2026-01-01") + pd.Timedelta(
        days=int(np.random.randint(0, 300))
    )
    customer_id = f"CUST-{np.random.randint(3000, 3500)}"
    platform = np.random.choice(platforms, p=[0.50, 0.35, 0.15])
    payment_method = np.random.choice(payment_methods)
    region = np.random.choice(regions, p=[0.35, 0.22, 0.15, 0.10, 0.08, 0.10])
    customer_rating = round(float(np.random.uniform(4.2, 5.0)), 1)
    is_flash_sale = np.random.choice(["Yes", "No"], p=[0.30, 0.70])

    basket_size = int(
        np.random.choice([1, 2, 3, 4, 5], p=[0.22, 0.30, 0.24, 0.14, 0.10])
    )

    chosen_items = []
    if np.random.rand() < 0.65:
        bundle = bundles[np.random.randint(0, len(bundles))]
        for item in bundle:
            if len(chosen_items) < basket_size and item not in chosen_items:
                chosen_items.append(item)

    while len(chosen_items) < basket_size:
        candidate = str(np.random.choice(all_names))
        if candidate not in chosen_items:
            chosen_items.append(candidate)

    for prod in chosen_items:
        qty = int(np.random.choice([1, 2], p=[0.85, 0.15]))
        unit_price_php = price_map[prod]
        discount_php = (
            round(float(unit_price_php * np.random.choice([0.0, 0.05, 0.10, 0.15])), 2)
            if is_flash_sale == "Yes"
            else 0.0
        )
        shipping_fee_php = 0.0 if region == "Metro Manila" else 85.0
        total_amount_php = round(
            (unit_price_php - discount_php) * qty + shipping_fee_php, 2
        )

        rows.append({
            "order_id": order_id,
            "order_date": order_date.strftime("%Y-%m-%d"),
            "customer_id": customer_id,
            "marketplace": platform,
            "region": region,
            "payment_method": payment_method,
            "product_name": prod,
            "category": categories_map[prod],
            "quantity": qty,
            "unit_price_php": unit_price_php,
            "discount_php": discount_php,
            "shipping_fee_php": shipping_fee_php,
            "total_amount_php": total_amount_php,
            "customer_rating": customer_rating,
            "flash_sale": is_flash_sale,
        })

df = pd.DataFrame(rows)

# Inject sample nulls and an outlier for cleaning demonstration
df.loc[2, "product_name"] = np.nan
df.loc[14, "unit_price_php"] = np.nan
df.loc[29, "total_amount_php"] = 9999999.0

output_file = "gaming_desk_orders.csv"
df.to_csv(output_file, index=False)

print(f"Saved '{output_file}' with shape: {df.shape}")
print("Columns:", list(df.columns))