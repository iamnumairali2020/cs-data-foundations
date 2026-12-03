import csv
import os
import random
import time

OUTPUT_FILE = "transactions.csv"
TARGET_BYTES = 2 * 1024 * 1024 * 1024  # 2 GiB (use 2_000_000_000 for decimal 2 GB)
BATCH_SIZE = 100_000

def generate_csv():
    start_time = time.time()
    
    # Epoch range for random timestamps (e.g., Jan 1, 2025 to Jan 1, 2026)
    start_ts = 1735689600
    end_ts = 1767225600
    
    transaction_id = 1

    # newline="" prevents extra blank lines on Windows
    with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["transaction_id", "customer_id", "amount", "timestamp"])

        # f.tell() checks current file size in bytes
        while f.tell() < TARGET_BYTES:
            batch = []
            for _ in range(BATCH_SIZE):
                cust_id = random.randint(1000, 999999)
                amount = round(random.uniform(1.0, 5000.0), 2)
                # ISO-8601 format string (or use raw epoch integer for smaller rows)
                ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(random.randint(start_ts, end_ts)))
                
                batch.append((transaction_id, cust_id, amount, ts))
                transaction_id += 1
            
            # writerows() writes the entire batch in C, much faster than looping writerow()
            writer.writerows(batch)

    elapsed = time.time() - start_time
    final_size_gb = os.path.getsize(OUTPUT_FILE) / (1024 ** 3)
    print(f"Generated {transaction_id - 1:,} rows ({final_size_gb:.2f} GiB) in {elapsed:.2f}s")

if __name__ == "__main__":
    generate_csv()