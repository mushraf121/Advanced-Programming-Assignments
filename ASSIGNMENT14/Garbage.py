import sys
import gc

class Node:
def __init__(self, name):
self.name = name
self.link = None

def __del__(self):
print(f"{self.name} is being garbage collected")

# Enable automatic garbage collection debugging (optional but useful)
gc.set_debug(gc.DEBUG_SAVEALL)

print("STEP 1: Create Nodes and form a cycle")
A = Node("A")
B = Node("B")

A.link = B
B.link = A

print("\nSTEP 2: Reference counts")
print("Refcount of A:", sys.getrefcount(A)) # includes temporary reference
print("Refcount of B:", sys.getrefcount(B))

print("\nSTEP 3: Delete external references")
del A
del B

print("Deleted A and B variables")

print("\nSTEP 4: Check garbage before collection")
print("Unreachable objects (before gc.collect):", len(gc.garbage))

print("\nSTEP 5: Force garbage collection")
collected = gc.collect()

print("Number of unreachable objects collected:", collected)

print("\nSTEP 6: Garbage list after collection")
print("Unreachable objects (after gc.collect):", len(gc.garbage))