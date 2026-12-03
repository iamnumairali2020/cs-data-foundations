The code itself was not me, but here is what it taught me:

1. Epoch ranges:
    - Computers started tracking time in seconds from Jan 1, 1970. The time was tracked
    in seconds. Each second from then till now. A range of time in seconds is called
    an epoch range.
2. Streaming/ bathing:
    - Obviously if I task my CPU with generating 40M rows, it would consume a significant
    amount of RAM. Instead, writing in chunks (e.g., 100K rows per iteration) keeps
    memory usage low.