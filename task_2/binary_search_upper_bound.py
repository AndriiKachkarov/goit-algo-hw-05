def binary_search_upper_bound(sorted_array: list[float], target: float) -> tuple[int, float | None]:
    """
    Performs binary search on a sorted array of floating-point numbers
    to find the "upper bound" (the smallest element >= target).

    Args:
        sorted_array (list[float]): The sorted list of numbers.
        target (float): The value to search for.

    Returns:
        tuple[int, float | None]: A tuple containing:
            1. The number of iterations performed.
            2. The upper bound (smallest element >= target), or None if no such element exists.
    """
    low = 0
    high = len(sorted_array) - 1
    upper_bound = None
    iterations = 0

    while low <= high:
        iterations += 1
        mid = (low + high) // 2

        if sorted_array[mid] >= target:
            upper_bound = sorted_array[mid]
            high = mid - 1
        else:
            low = mid + 1

    return iterations, upper_bound