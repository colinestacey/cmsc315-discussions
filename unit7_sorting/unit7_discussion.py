"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.

- Author: Colin Stacey
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Create a copy of lst so the original list is not affected.
    copied_lst = lst.copy()
    n = len(copied_lst)

    for i in range(n - 1):
        swapped = False

        # Subtract i to skip sorted elements
        for j in range(n - 1 - i):

            # If adjacent elements are out of order, swap their positions.
            if copied_lst[j] > copied_lst[j + 1]:
                copied_lst[j], copied_lst[j + 1] = copied_lst[j + 1], copied_lst[j]
                swapped = True

        # If no swaps occur after a full pass, the list is already sorted.
        if not swapped:
            break

    return copied_lst


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # A list of length one or zero is already sorted
    if len(lst) <= 1:
        # Recursion stopping point
        return lst

    # Divide the list into two partitions
    mid_index = len(lst) // 2
    left_half = lst[:mid_index]
    right_half = lst[mid_index:]

    # Recursively sort left and right partitions
    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)

    # Merge the left and right partitions in sorted order
    return merge(sorted_left, sorted_right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """

    # Initialize a new list to store merged elements
    merged_list = []
    left_index = 0
    right_index = 0

    # Merge will compare partitions until one runs out of elements to compare.
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged_list.append(left[left_index])
            left_index += 1
        else:
            merged_list.append(right[right_index])
            right_index += 1

    # Append the remaining elements in the left partition to the merged list.
    while left_index < len(left):
        merged_list.append(left[left_index])
        left_index += 1

    # Append the remaining elements in the right partition to the merged list.
    while right_index < len(right):
        merged_list.append(right[right_index])
        right_index += 1

    return merged_list

def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    download_speeds = [284.6, 312.8, 197.4, 325.1, 268.3, 153.7, 298.5, 241.9]
    print("Unsorted list of download speeds (Mbps):", download_speeds)

    # Sort the list of download speeds and display them
    bubble_result = bubble_sort(download_speeds)
    merge_result = merge_sort(download_speeds)
    print("Sorted list of download speeds using Bubble Sort:", bubble_result)
    print("Sorted list of download speeds using Merge Sort:", merge_result)

    # Compare the results of the sorting algorithms
    if bubble_result == merge_result:
        print("Both algorithms produced the same result.")

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    upload_speeds = [22, 15, 38, 12, 45, 28, 8, 32, 19, 50]
    print("Unsorted list of upload speeds (Mbps):", upload_speeds)

    # Sort the list of upload speeds and display them
    bubble_result = bubble_sort(upload_speeds)
    merge_result = merge_sort(upload_speeds)
    print("Sorted list of upload speeds using Bubble Sort:", bubble_result)
    print("Sorted list of upload speeds using Merge Sort:", merge_result)

    # Compare the results of the sorting algorithms
    if bubble_result == merge_result:
        print("Both algorithms produced the same result.")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # In the case of an empty list, Bubble Sort skips its loops because no elements exist.
    # Merge Sort returns the list immediately because the base case is met. A list
    # with a size of one or zero is already sorted.
    empty_list = []
    bubble_result = bubble_sort(empty_list)
    merge_result = merge_sort(empty_list)
    print("Calling bubble_sort() on an empty list:", bubble_result)
    print("Calling merge_sort() on an empty list:", merge_result)

    # For Bubble Sort, a reverse-sorted list is the worst case scenario
    # because it requires the maximum number of comparisons and swaps.
    # The result is a time complexity of O(n²).

    # Merge Sort still has a time complexity of O(n log n) regardless
    # of the original order of the elements. It will recursively divide
    # the list into halves and process the elements at each level of recursion.

    reverse_sorted_list = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    bubble_result = bubble_sort(reverse_sorted_list)
    merge_result = merge_sort(reverse_sorted_list)
    print("\nOriginal reverse-sorted list:", reverse_sorted_list)
    print("Calling bubble_sort() on a reverse-sorted list:", bubble_result)
    print("Calling merge_sort() on a reverse-sorted list:", merge_result)


if __name__ == "__main__":
    main()