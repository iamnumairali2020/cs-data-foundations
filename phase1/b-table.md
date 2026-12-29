# Notes for B-Table:
- Self-balancing search tree
    - For systems that read and write large blocks of data (e.g. databases & file systems on disk)
- Hash tables are good for EXACT-MATCH lookups, a B-Tree keeps everything sorted.
    - The lookups are fast at O(log n) because every time it goes down, the time halves.