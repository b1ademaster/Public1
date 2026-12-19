def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [item for item in arr if item < pivot]
    middle = [item for item in arr if item == pivot]
    right = [item for item in arr if item > pivot]

    return quick_sort(left) + middle + quick_sort(right)


if __name__ == "__main__":
    numbers = [3, 6, 1, 8, 2, 9, 4, 7, 5]
    print(quick_sort(numbers))
