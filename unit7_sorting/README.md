# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and contrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

This assignment helped me develop a better understanding of sorting algorithms and the importance of considering time complexity when working with different datasets. With Bubble Sort, I learned about minimizing the number of comparisons, and with Merge Sort I learned about how to break a list into halves using recursion. Testing edge cases also helped me to understand how these algorithms behave for different conditions.

The most difficult thing for me in this assignment was understanding the order of recursive calls and merges. I was able to overcome this by paying attention to why there's a base case, and that each recursive call returns a sorted partition that can then be combined with a different partition that also is sorted.

Bubble Sort is simple to code and understand, and it is useful when the size of the array is small or when the data is almost sorted. Best case time is O(n) and worst case time is O(n²), the average case is O(n²). While Merge Sort needs extra memory space for partitioning and merging, it has a time complexity of O(n log n) in all cases. If I had to sort a few Internet speed measurements, Bubble Sort would work just fine. But, if I want to sort a lot of network performance measurements, I would want to use Merge Sort.