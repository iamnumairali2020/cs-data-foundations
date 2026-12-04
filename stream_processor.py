import csv
import functools
import time
from datetime import datetime

INPUT_FILE = "transactions.csv"
USD_TO_CAD_RATE = 1.38  # Example normalization factor

# 1. Extract: Generator reading line-by-line from disk
def read_transactions(filepath):
    with open(filepath, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            yield row

# 2. Transform (Filter): Yield only transactions strictly over $50
def filter_high_value(rows, threshold=50.0):
    for row in rows:
        amount = float(row["amount"])
        if amount > threshold:
            row["amount"] = amount
            yield row

# 3. Transform (Parse & Normalize): Parse ISO timestamp and normalize currency
def normalize_records(rows, exchange_rate=1.0):
    for row in rows:
        # Parse ISO-8601 string into a datetime object (or Unix epoch)
        row["timestamp"] = datetime.strptime(row["timestamp"], "%Y-%m-%dT%H:%M:%SZ")
        # Normalize currency (e.g., USD to CAD)
        row["amount"] = round(row["amount"] * exchange_rate, 2)
        yield row

# 4. Load / Aggregate: Accumulate total spend per customer_id using reduce
def accumulate_spend(totals, row):
    cust_id = row["customer_id"]
    totals[cust_id] = totals.get(cust_id, 0.0) + row["amount"]
    return totals

def run_pipeline():
    start_time = time.time()

    # Chain the generators (no data is read yet; this just builds the pipeline)
    raw_stream = read_transactions(INPUT_FILE)
    filtered_stream = filter_high_value(raw_stream, threshold=50.0)
    normalized_stream = normalize_records(filtered_stream, exchange_rate=USD_TO_CAD_RATE)

    # Consume the stream with functools.reduce
    customer_totals = functools.reduce(accumulate_spend, normalized_stream, {})

    elapsed = time.time() - start_time
    print(f"Processed pipeline in {elapsed:.2f}s")
    print(f"Unique customers over $50: {len(customer_totals):,}")

    # Display sample output (top 5 customers by spend)
    top_5 = sorted(customer_totals.items(), key=lambda x: x[1], reverse=True)[:5]
    for cust_id, total in top_5:
        print(f"Customer {cust_id}: ${total:,.2f}")

if __name__ == "__main__":
    run_pipeline()