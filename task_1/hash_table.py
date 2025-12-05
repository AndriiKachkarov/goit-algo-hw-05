class HashTable:
    """
    A Hash Table implementation using chaining for collision resolution.
    """
    def __init__(self, size):
        """
        Initializes the hash table with a specified size.
        Each element of the table is a list (bucket) for storing key-value pairs.
        """
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        """
        Calculates the hash for a key and returns the table index.
        """
        return hash(key) % self.size

    def insert(self, key, value):
        """
        Inserts a key-value pair into the hash table.
        If the key already exists, its value is updated.
        """
        key_hash = self.hash_function(key)
        key_value = [key, value]

        for pair in self.table[key_hash]:
            if pair[0] == key:
                pair[1] = value
                return True

        self.table[key_hash].append(key_value)
        return True

    def get(self, key):
        """
        Retrieves the value associated with a key.
        Returns None if the key is not found.
        """
        key_hash = self.hash_function(key)

        for pair in self.table[key_hash]:
            if pair[0] == key:
                return pair[1]

        return None

    def delete(self, key):
        """
        Deletes a key-value pair from the hash table.
        Returns True if the deletion was successful, False otherwise.
        """
        key_hash = self.hash_function(key)
        bucket = self.table[key_hash]

        for i, pair in enumerate(bucket):
            if pair[0] == key:
                del bucket[i]
                return True

        return False