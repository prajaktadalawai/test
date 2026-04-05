def binary_search(arr, target):
    """
    Searches for a target value within a sorted array using binary search.

    Args:
        arr: A sorted list of elements.
        target: The value to search for.

    Returns:
        The index of the target in the array if found, otherwise -1.
    """
    low = 0
    high = len(arr) - 1

    while low <= high:
        # Find the middle element
        mid = (low + high) // 2

        # Check if the target is present at mid
        if arr[mid] == target:
            return mid

        # If target is greater, ignore the left half
        elif arr[mid] < target:
            low = mid + 1

        # If target is smaller, ignore the right half
        else:
            high = mid - 1

    # Target was not found in the array
    return -1

# --- Example Usage ---
# Ensure your array is sorted before using binary search
my_list = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
item_to_find = 23

result = binary_search(my_list, item_to_find)

if result != -1:
    print(f"Element {item_to_find} is present at index {result}")
else:
    print(f"Element {item_to_find} is not present in the array")
