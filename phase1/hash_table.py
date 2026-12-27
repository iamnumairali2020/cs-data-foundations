class HashTable:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.size = 0
        self.buckets = [[] for _ in range(self.capacity)]

    def _hash(self, key):
        hash_value = 0
        str_key = str(key)
        for char in str_key:
            hash_value = (hash_value * 31 + ord(char))
        return hash_value % self.capacity

    def put(self, key, value):
        bucket_index = self._hash(key)
        bucket = self.buckets[bucket_index]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return

        bucket.append((key, value))
        self.size += 1

        if self.size / self.capacity > 0.75:
            self._resize()

    def get(self, key):
        bucket_index = self._hash(key)
        bucket = self.buckets[bucket_index]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        raise KeyError(key)

    def delete(self, key):
        bucket_index = self._hash(key)
        bucket = self.buckets[bucket_index]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(i)
                self.size -= 1
                return
        raise KeyError(key)

    def _resize(self):
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        for bucket in old_buckets:
            for pair in bucket:
                self.put(pair[0], pair[1])