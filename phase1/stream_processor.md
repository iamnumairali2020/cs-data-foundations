1. `read_transactions` (Extract step):
    - Opens the CSV file, turns every row into a Python dict.
    - `yield row` -> instead of reading all rows into a list, the extract functions pauses
    and hands off one row at a time whenever the next step asks for it (the transform function).
2. `filter_high_volume` (Transformation Step):
    - As each stream comes from step 1, this function transforms the `amount` column which is a
    `string` to a `float` and checks if it is greater than `50.00`.
    - This step is a transformational step which filters out all rows which are less than `50.00`.
3. `normalize_records` (Parse & Normalize):
    - Takes the filters from the second transformational step, converts the text timestamp into
    an actual Python datetime object (this is useful for filtering date events later on).
    - Multiplies amount by 1.38 and rounds to 2 decimal places (USD TO CAD).
4. `accumulate_spend` (Aggregate):
    - Accumulates totals by customer_id

The above is an ETL pipeline where data is cleaned and transformed before saving it:
    - Only processed data is saved (so in this example, the file enters we transform and we 
    load only the processed or FINAL data into the warehouse).
    - ELT on the other hand loads everything first and then transformations can happen
    on the fly using SQL. Where ETL would require reprocessing everything, ELT has data already
    loaded so you don't have to reprocess everything, instead you write a SQL transformation script
    that provides you with the data needed. 
    - ETL is more secure as PII and high security data never lands in your warehouse whereas ELT
    everything lands in your warehouse and then you transform it.
    - ELT is better for cloud (loading everything because they have a lot of compute power) whereas
    ETL is better for on the fly Python/ Spark executions. 