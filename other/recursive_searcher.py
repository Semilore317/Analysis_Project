from typing import List

# QUESTION 7 - BONUS
def recursive_search(arr: list, target: int, index: int = 0) -> int:
    """
    recursively search for a target number in a list.
    return index if found, -1 if not found.
    """
    if index >= len(arr):
        return -1

    if arr[index] == target:
        return index

    return recursive_search(arr, target, index + 1)