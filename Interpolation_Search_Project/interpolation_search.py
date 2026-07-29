import time

def interpolation(arr, target):
    low, high = 0, len(arr) - 1
    comparisons = 0

    while low <= high and arr[low] <= target <= arr[high]:
        comparisons += 1

        if low == high:
            if arr[low] == target:
                return low, comparisons
            return -1, comparisons

        if arr[high] == arr[low]:
            if arr[low] == target:
                return low, comparisons
            break

        # Formula for calculating position
        position = low + int(
            ((target - arr[low]) * (high - low))
            / (arr[high] - arr[low])
        )

        if arr[position] == target:
            return position, comparisons
        elif arr[position] < target:
            low = position + 1
        else:
            high = position - 1

    return -1, comparisons


def performance():
    array = [11, 22, 33, 44, 55, 66, 77, 88, 99]
    target = 55

    start_time = time.time()
    index, comparisons = interpolation(array, target)
    end_time = time.time()

    print(f"Index: {index}, Comparisons: {comparisons}")
    print(f"Time taken: {end_time - start_time:.10f} seconds")


performance()