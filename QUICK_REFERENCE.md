# Quick Reference Card - Complexity Optimization

## 📋 Common Complexity Patterns

### O(1) - Constant Time
```python
# Array/dict access
value = my_dict[key]
item = my_list[0]

# Hash map operations
my_dict[key] = value
my_set.add(item)
```

### O(log n) - Logarithmic
```python
# Binary search
import bisect
index = bisect.bisect_left(sorted_list, target)

# Balanced tree operations
```

### O(n) - Linear
```python
# Single loop
for item in items:
    process(item)

# List comprehension
result = [transform(x) for x in items]

# Hash map aggregation
from collections import defaultdict
groups = defaultdict(list)
for item in items:
    groups[item.key].append(item)
```

### O(n log n) - Linearithmic
```python
# Efficient sorting
items.sort()
sorted_items = sorted(items, key=lambda x: x.value)
```

### O(n²) - Quadratic (AVOID!)
```python
# Nested loops
for i in items:
    for j in items:
        compare(i, j)

# Finding duplicates with linear search
duplicates = []
for item in items:
    if item in duplicates:  # O(n) search!
        continue
    duplicates.append(item)
```

---

## 🔄 Optimization Patterns

### Pattern 1: Linear Search → Hash Map
```python
# BEFORE: O(n) per lookup
if value in my_list:  # O(n)
    ...

# AFTER: O(1) per lookup
if value in my_set:  # O(1)
    ...
```

### Pattern 2: Nested Loops → Hash Map Aggregation
```python
# BEFORE: O(n²)
for key in unique_keys:
    total = 0
    for item in items:
        if item.key == key:
            total += item.value

# AFTER: O(n)
from collections import defaultdict
totals = defaultdict(int)
for item in items:
    totals[item.key] += item.value
```

### Pattern 3: Multiple Passes → Single Pass
```python
# BEFORE: O(n * m)
result = items
for filter_func in filters:
    result = [x for x in result if filter_func(x)]

# AFTER: O(n)
result = [x for x in items if all(f(x) for f in filters)]
```

### Pattern 4: Custom Sort → Built-in Sort
```python
# BEFORE: O(n²) bubble sort
for i in range(len(arr)):
    for j in range(len(arr) - i - 1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]

# AFTER: O(n log n) timsort
arr.sort()
arr.sort(key=lambda x: x.value, reverse=True)
```

---

## 🛠️ Python Built-in Complexity

### Lists
| Operation | Complexity |
|-----------|------------|
| `list[i]` | O(1) |
| `list.append(x)` | O(1) |
| `list.insert(i, x)` | O(n) |
| `list.remove(x)` | O(n) |
| `x in list` | O(n) |
| `list.sort()` | O(n log n) |

### Dictionaries
| Operation | Complexity |
|-----------|------------|
| `dict[key]` | O(1) |
| `dict[key] = value` | O(1) |
| `del dict[key]` | O(1) |
| `key in dict` | O(1) |
| `dict.items()` | O(n) |

### Sets
| Operation | Complexity |
|-----------|------------|
| `x in set` | O(1) |
| `set.add(x)` | O(1) |
| `set.remove(x)` | O(1) |
| `set1 & set2` | O(min(len(set1), len(set2))) |
| `set1 | set2` | O(len(set1) + len(set2)) |

---

## 🎯 Quick Decision Guide

### Use Lists When:
- You need ordering
- You need indexing
- You rarely search
- You append to end

### Use Sets When:
- You need uniqueness
- You check membership often
- Order doesn't matter
- You do set operations

### Use Dicts When:
- You need key-value pairs
- You need O(1) lookup
- You aggregate by key
- You count occurrences

### Use Sorting When:
- You need top-K items: `sorted(items)[:k]`
- You need ranking
- Binary search after sort

---

## 🚀 Optimization Checklist

Before optimizing:
- [ ] Profile the code
- [ ] Identify bottleneck
- [ ] Measure current performance
- [ ] Set performance goal

When optimizing:
- [ ] Choose right data structure
- [ ] Minimize iterations
- [ ] Use built-in functions
- [ ] Avoid unnecessary copies
- [ ] Cache repeated calculations

After optimizing:
- [ ] Measure new performance
- [ ] Verify correctness
- [ ] Check edge cases
- [ ] Document changes
- [ ] Compare before/after

---

## 📊 Performance Estimation

### Rule of Thumb (modern computer, n = 10,000):
- O(1): instant (microseconds)
- O(log n): ~13 operations
- O(n): ~10,000 operations (milliseconds)
- O(n log n): ~130,000 operations (tens of milliseconds)
- O(n²): ~100,000,000 operations (seconds)
- O(2ⁿ): impractical

### Scaling Impact:
| Algorithm | n=100 | n=1,000 | n=10,000 | n=100,000 |
|-----------|-------|---------|----------|-----------|
| O(1) | 1 | 1 | 1 | 1 |
| O(log n) | 7 | 10 | 13 | 17 |
| O(n) | 100 | 1K | 10K | 100K |
| O(n log n) | 664 | 10K | 130K | 1.7M |
| O(n²) | 10K | 1M | 100M | 10B |

---

## 🔍 Code Smell Detection

### Red Flags:
```python
# 🚩 Nested loops with same data
for item1 in items:
    for item2 in items:
        ...

# 🚩 Linear search in loop
for item in large_list:
    if target in another_large_list:  # O(n) inside O(n)
        ...

# 🚩 Repeated filtering
filtered1 = [x for x in data if cond1(x)]
filtered2 = [x for x in filtered1 if cond2(x)]
filtered3 = [x for x in filtered2 if cond3(x)]

# 🚩 Custom sorting algorithm
for i in range(len(arr)):
    for j in range(i, len(arr)):
        ...
```

### Green Lights:
```python
# ✅ Hash map for grouping
from collections import defaultdict
groups = defaultdict(list)
for item in items:
    groups[item.key].append(item)

# ✅ Set for membership
valid_ids = set(valid_list)
for item in items:
    if item.id in valid_ids:  # O(1)
        ...

# ✅ Combined filtering
filtered = [x for x in data 
            if cond1(x) and cond2(x) and cond3(x)]

# ✅ Built-in sorting
sorted_items = sorted(items, key=lambda x: x.value)
```

---

## 💡 Common Gotchas

### Gotcha 1: List vs Set Membership
```python
# SLOW: O(n) per check
my_list = [1, 2, 3, ..., 1000]
if value in my_list:  # Checks every element!
    ...

# FAST: O(1) per check
my_set = {1, 2, 3, ..., 1000}
if value in my_set:  # Hash lookup!
    ...
```

### Gotcha 2: Repeated Dictionary Lookups
```python
# SLOW: Multiple lookups
if key in my_dict:
    value = my_dict[key]
    result = value * 2

# FAST: Single lookup with get
value = my_dict.get(key)
if value is not None:
    result = value * 2
```

### Gotcha 3: String Concatenation in Loop
```python
# SLOW: Creates new string each iteration
result = ""
for item in items:
    result += str(item)  # O(n²) overall!

# FAST: Join at end
result = "".join(str(item) for item in items)  # O(n)
```

### Gotcha 4: List Comprehension vs Filter
```python
# BOTH ARE O(n) - use what's clearest
filtered = [x for x in items if condition(x)]
filtered = list(filter(condition, items))

# But comprehension is usually faster in Python
```

---

## 🎓 Study Tips

1. **Trace by hand**: Walk through with small input (n=5)
2. **Count operations**: How many comparisons? Assignments?
3. **Look for patterns**: Nested loops? Linear search?
4. **Test with scale**: Try n=10, 100, 1000, 10000
5. **Profile real code**: Use cProfile, timeit
6. **Visualize**: Draw diagrams of data flow
7. **Compare alternatives**: Try different approaches
8. **Read source**: Check Python's implementation

---

## 📌 Remember

> "Premature optimization is the root of all evil" - Donald Knuth

1. Make it work first
2. Make it right
3. Make it fast (if needed)

But also:

> "Bad algorithms at scale will ruin your day"

Choose good algorithms from the start when dealing with:
- Database queries
- Large datasets
- Real-time processing
- User-facing APIs

---

## 🔗 Resources

- Big-O Cheat Sheet: https://www.bigocheatsheet.com/
- Python Time Complexity: https://wiki.python.org/moin/TimeComplexity
- VisuAlgo: https://visualgo.net/ (algorithm visualization)
- Python Performance Tips: https://wiki.python.org/moin/PythonSpeed

---

**Keep this card handy while coding! 🚀**
