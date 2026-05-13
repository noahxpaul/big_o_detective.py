#PART 1: For each of the following functions, determine the Big O time complexity and explain your reasoning.

# Function A is constant because it only accesses the first element of the list, regardless of the size of the list.
def get_first(data):
    return data[0]

# Function B is linear because it must check each element in the list once to count how many times the target appears.
def count_matches(data, target):
    count = 0
    for item in data:
        if item == target:
            count += 1
    return count

# Function C is quadratic because it compares every element to every other element, resulting in n² comparisons.
def all_pairs(data):
    pairs = []
    for i in range(len(data)):
        for j in range(len(data)):
            pairs.append((data[i], data[j]))
    return pairs

# Function D is logarithmic because it repeatedly divides the input in half until it finds the target or determines it's not present.
def mystery(n):
    count = 0
    while n > 1:
        n = n // 2
        count += 1
    return count

# Function E is linear because it processes each element of the list once to calculate the total, sort the data, and access the first element. The sorting step dominates the time complexity, making it O(n log n).
def process(data):
    total = sum(data)           # Line 1
    sorted_data = sorted(data)  # Line 2
    first = data[0]             # Line 3
    return total, sorted_data, first



# PART 2: Write two different functions that both count how many pairs of numbers in a list sum to a given target. One should be O(n²) (nested loops), the other should be O(n) (using a set or dictionary).

def count_pairs_nested(data):
    """Count pairs using nested loops. O(n²)"""
    count = 0
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            if data[i] == data[j]:
                count += 1
    return count

def count_pairs_set(data):
    """Count pairs using a set. O(n)"""
    seen = set()
    for item in data:           # One pass through the data: O(n)
        if item in seen:        # Set lookup: O(1)
            return True
        seen.add(item)          # Set insertion: O(1)
    return False

# Benchmark both on lists of size 1,000, 5,000, and 10,000 using the timing pattern from big_o_demo.py.
import time
import random

def benchmark(func, data):
    """Time how long a function takes to run."""
    start = time.time()
    result = func(data)
    end = time.time()
    return end - start

# Generate test data with no duplicates (worst case — must check everything)
sizes = [1000, 5000, 10000]

print(f"{'n':>7}  |  {'Nested (n²)':>12}  |  {'Set (n)':>10}")
print("-" * 50)

for size in sizes:
    data = list(range(size))        # No duplicates — forces full scan
    random.shuffle(data)            # Randomize order

    t1 = benchmark(count_pairs_nested, data)
    t2 = benchmark(count_pairs_set, data)

    print(f"n={size:>6}  |  Nested: {t1:>10.4f}s  |  Set: {t2:12.4f}s")