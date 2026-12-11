"""Grow the sample data to about 1,000 orders. Seeded, so output is repeatable. Used to Generate the Fake DATA.

python support/generate_data.py            1,000 orders
python support/generate_data.py 100000     for the speed test
"""
import csv
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).parent
AS_OF = datetime(2026, 12, 10, 12, 0)  # "today" for the generated data

# The four sample rows from the assignment, unchanged. shipped_at is my extra column,
# left blank because the sample does not say when they shipped.
SAMPLE_ORDERS = [
    ["DB10231", "9876500011", "Asha R", "2026-11-20T10:12:00", "shipped", "Delhivery", "DL883201", "560034", "Cold Brew 6-pack x1", 540, ""],
    ["DB10232", "9876500022", "Rohit K", "2026-11-21T14:40:00", "delivered", "BlueDart", "BD772110", "400050", "Beans 250g x2", 798, ""],
    ["DB10233", "9876500011", "Asha R", "2026-11-25T09:05:00", "packed", "", "", "560034", "Instant Coffee x3", 747, ""],
    ["DB10234", "9876500033", "Meera S", "2026-11-18T18:22:00", "returned", "Delhivery", "DL883355", "110017", "Cold Brew 6-pack x1", 540, ""],
]
HEADER = ["order_id", "customer_phone", "customer_name", "created_at", "status",
          "courier", "awb", "pincode", "items", "total", "shipped_at"]

# The first two tickets are from the assignment; the rest exercise the other cases.
TICKETS = [
    ["T501", "9876500011", "2026-11-26T11:00:00", "whatsapp", "where is my order??", "open"],
    ["T502", "9876500033", "2026-11-26T12:30:00", "email", "I never got my coffee, refund please", "open"],
    ["T503", "9876500022", "2026-12-08T09:15:00", "whatsapp", "tracking says delivered but I have nothing", "open"],
    ["T504", "9876500011", "2026-12-09T18:40:00", "email", "Still waiting. Please reply.", "open"],
    ["T505", "9000000000", "2026-12-09T19:00:00", "whatsapp", "order kab aayega?", "open"],
    ["T506", "9876500022", "2026-11-23T10:00:00", "email", "Can I get an invoice?", "closed"],
]

PRODUCTS = [("Cold Brew 6-pack", 540), ("Hazelnut Cold Brew 6-pack", 594),
            ("Beans 250g", 399), ("Instant Coffee", 249)]
COURIERS = [("Delhivery", "DL"), ("BlueDart", "BD"), ("XpressBees", "XB")]
FIRST = "Aarav Asha Diya Farhan Gurpreet Isha Karan Meera Neha Pooja Rahul Rohit Sana Sneha Vikram Zoya".split()
PINCODES = ["110017", "122002", "201301", "302001", "380015", "400050", "411045",
            "500081", "560034", "560102", "600042", "700091"]

# Create new recored.
def make_order(number, customer, rng):
    phone, name, pincode = customer
    created = AS_OF - timedelta(minutes=rng.randint(60, 70 * 24 * 60))
    age_days = (AS_OF - created).days
    if age_days < 1:
        status = "packed"
    elif age_days < 7:
        status = rng.choices(["packed", "shipped", "delivered"], [2, 6, 2])[0]
    else:  # mostly finished, with a few stuck in transit so the flag has work to do
        status = rng.choices(["delivered", "returned", "shipped"], [92, 5, 3])[0]
    courier = awb = shipped_at = ""
    if status != "packed":
        courier, prefix = rng.choice(COURIERS)
        awb = f"{prefix}{1_000_000 + number}"  # 7 digits: never collides with the 6-digit samples
        shipped = min(created + timedelta(hours=rng.randint(12, 48)), AS_OF)
        shipped_at = shipped.isoformat(timespec="seconds")
    product, price = rng.choice(PRODUCTS)
    quantity = rng.choices([1, 2, 3], [70, 22, 8])[0]
    return [f"DB{number}", phone, name, created.isoformat(timespec="seconds"), status,
            courier, awb, pincode, f"{product} x{quantity}", price * quantity, shipped_at]

# Generate 1000 Row
def generate(total=1000, seed=42):
    rng = random.Random(seed)
    customers = [(f"{9100000000 + i * 7919}", f"{rng.choice(FIRST)} {rng.choice('ABDGKMNPRSTV')}",
                  rng.choice(PINCODES)) for i in range(int(total * 0.6))]
    new = [make_order(10235 + i, rng.choice(customers), rng) for i in range(total - len(SAMPLE_ORDERS))]
    return SAMPLE_ORDERS + new

# store into the FIle
def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


if __name__ == "__main__":
    total = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    write_csv(HERE / "orders.csv", HEADER, generate(total))
    write_csv(HERE / "tickets.csv",
              ["ticket_id", "customer_phone", "created_at", "channel", "message", "status"], TICKETS)
    print(f"Wrote {total} orders and {len(TICKETS)} tickets to {HERE}")
