# What is a hash table?
- It is a data structure that stores information in key-value pairs for fast data lookup, insertion, or deletion.
    - Data has a key, and that key is paired with the value which is the actual data (like a dictionary).
- The `hash` function converts the `key` into a numerical code. 
    - Ex. 'Honda' gets turned to a code `#42`.
- The hash table has a fixed size for the buckets:
    - Buckets are basically the amount of slots we want to store information in (ex. We can store information in 5 slots)
    - Each value goes in as follows:
        - The hashed value is divided by modulo of the size (to yield a slot number strictly less than the amount of slots)
        - Each corresponding key goes in its slot