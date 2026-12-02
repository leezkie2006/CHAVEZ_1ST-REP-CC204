def build_array(full_name):
    """Keep letters only, discard duplicates and symbols."""
    unsorted = []
    for ch in full_name.upper():
        if ch.isalpha() and ch not in unsorted:
            unsorted.append(ch)
    return unsorted


def bubble_sort(arr):
    arr = arr[:]                      # copy so the original stays unsorted
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


if __name__ == "__main__":
    full_name = "Jhon Lee Talledo Chavez"

    unsorted_array = build_array(full_name)
    sorted_array = bubble_sort(unsorted_array)

    print("Unsorted:", unsorted_array)
    print("Sorted  :", sorted_array)