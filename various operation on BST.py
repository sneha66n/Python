class Node:
    def __init__(s, k): s.k, s.l, s.r = k, None, None

def ins(r, k):
    if not r: return Node(k)
    if k < r.k: r.l = ins(r.l, k)
    elif k > r.k: r.r = ins(r.r, k)
    return r

def sea(r, k):
    if not r or r.k == k: return r
    return sea(r.l, k) if k < r.k else sea(r.r, k)

def minV(n):
    while n.l: n = n.l
    return n

def dele(r, k):
    if not r: return r
    if k < r.k: r.l = dele(r.l, k)
    elif k > r.k: r.r = dele(r.r, k)
    else:
        if not r.l: return r.r
        if not r.r: return r.l
        t = minV(r.r); r.k = t.k; r.r = dele(r.r, t.k)
    return r

def ino(r):
    if r: ino(r.l); print(r.k, end=' '); ino(r.r)

r = None
n = int(input("How many values to insert? "))
for _ in range(n):
    r = ins(r, int(input("Enter value: ")))

while True:
    c = int(input("\n1.Insert 2.Delete 3.Search 4.Display 5.Exit: "))
    if c == 1: r = ins(r, int(input("Value: ")))
    elif c == 2: r = dele(r, int(input("Delete: ")))
    elif c == 3: print("Found" if sea(r, int(input("Search: "))) else "Not Found")
    elif c == 4: print("Inorder:", end=' '); ino(r); print()
    elif c == 5: break
    else: print("Invalid choice!")
