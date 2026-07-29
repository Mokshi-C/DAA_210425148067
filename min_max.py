
import random

class comparison_count:
    def __init__(self):
        self.count = 0

    def reset(self):
        self.count = 0

    def increment(self, amount=1):
        self.count += amount

    def value(self):
        return self.count


comparison_counter = comparison_count()

def min_max_dc(arr, low, high):
    # Base case: single element
    if low == high:
        return arr[low], arr[low]
    # Base case: two elements
    if high == low + 1:
        comparison_counter.increment()
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        return arr[high], arr[low]
 
    # Divide
    mid = (low + high) // 2
    lmin, lmax = min_max_dc(arr, low, mid)
    rmin, rmax = min_max_dc(arr, mid + 1, high)
 
    # Conquer: combine with 2 comparisons
    comparison_counter.increment()
    overall_min = lmin if lmin < rmin else rmin
    comparison_counter.increment()
    overall_max = lmax if lmax > rmax else rmax
    return overall_min, overall_max
 
def min_max_naive(arr):
    mn, mx = arr[0], arr[0]
    comps = 0
    for x in arr[1:]:
        comps += 1
        if x < mn: mn = x
        comps += 1
        if x > mx: mx = x
    return mn, mx, comps
 
# --- Demonstration on small array ---
arr = [3, 1, 7, 4, 9, 2, 8, 5, 6, 0]
comparison_counter.reset()
mn, mx = min_max_dc(arr, 0, len(arr) - 1)
dc_comps = comparison_counter.value()
_, _, naive_comps = min_max_naive(arr)
print(f'Array: {arr}')
print(f'Min: {mn}, Max: {mx}')
print(f'D&C Comparisons: {dc_comps}')
print(f'Naive Comparisons: {naive_comps}')
 
# --- Performance Analysis ---
print(f'\n{"Size":>8} {"DC Comps":>12} {"Naive Comps":>14} {"Formula 3n/2-2":>16}')
print('-' * 56)
for size in [10, 100, 1000, 10000]:
    arr = [random.randint(1, 10000) for _ in range(size)]
    comparison_counter.reset()
    mn, mx = min_max_dc(arr, 0, len(arr) - 1)
    dc = comparison_counter.value()
    _, _, naive = min_max_naive(arr)
    formula = 3 * size // 2 - 2
    print(f'{size:>8} {dc:>12} {naive:>14} {formula:>16}')
