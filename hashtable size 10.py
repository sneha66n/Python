class HashTable:
    def __init__(self):
        self.size = 10
        self.table = [[] for _ in range(self.size)]

    def hash_func(self, key):
        return key % self.size

    def insert(self, key, value):
        index = self.hash_func(key)
        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value
                return
        self.table[index].append([key, value])

    def search(self, key):
        index = self.hash_func(key)
        for pair in self.table[index]:
            if pair[0] == key:
                return pair[1]
        return None

    def delete(self, key):
        index = self.hash_func(key)
        for pair in self.table[index]:
            if pair[0] == key:
                self.table[index].remove(pair)
                return True
        return False

    def display(self):
        for i in range(self.size):
            print(i, ":", self.table[i])

h = HashTable()
while True:
    print("\n1. Insert\n2. Search\n3. Delete\n4. Display\n5. Exit")
    ch = input("Enter your choice: ")

    if ch == '1':
        k = int(input("Enter key (integer): "))
        v = input("Enter value: ")
        h.insert(k, v)
    elif ch == '2':
        k = int(input("Enter key to search: "))
        res = h.search(k)
        print("Value:", res if res else "Not found")
    elif ch == '3':
        k = int(input("Enter key to delete: "))
        if h.delete(k):
            print("Deleted successfully")
        else:
            print("Key not found")
    elif ch == '4':
        h.display()
    elif ch == '5':
        break
    else:
        print("Invalid choice!")
