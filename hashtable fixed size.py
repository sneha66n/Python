class HashTable:
    def __init__(self):
        self.size = 10
        self.table = [None] * self.size

    def hash_func(self, key):
        return key % self.size

    def insert(self, key):
        i = self.hash_func(key)
        for _ in range(self.size):
            if self.table[i] is None:
                self.table[i] = key
                print("Inserted!")
                return
            i = (i + 1) % self.size
        print("Table Full!")

    def search(self, key):
        i = self.hash_func(key)
        for _ in range(self.size):
            if self.table[i] == key:
                print(f"Key {key} found at index {i}")
                return
            i = (i + 1) % self.size
        print("Not Found!")

    def delete(self, key):
        i = self.hash_func(key)
        for _ in range(self.size):
            if self.table[i] == key:
                self.table[i] = None
                print("Deleted!")
                return
            i = (i + 1) % self.size
        print("Key Not Found!")

    def display(self):
        for i in range(self.size):
            print(i, ":", self.table[i])

h = HashTable()
while True:
    print("\n1.Insert  2.Search  3.Delete  4.Display  5.Exit")
    ch = input("Enter choice: ")

    if ch == '1':
        h.insert(int(input("Enter key: ")))
    elif ch == '2':
        h.search(int(input("Enter key: ")))
    elif ch == '3':
        h.delete(int(input("Enter key: ")))
    elif ch == '4':
        h.display()
    elif ch == '5':
        break
    else:
        print("Invalid choice!")
