# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compared Bubble Sort and Merge Sort using Python.

## Learning Objectives

- Implemented Bubble Sort using adjacent comparisons and swaps.
- Implemented Merge Sort using recursion and merging.
- Demonstrated divide-and-conquer.
- Compared algorithm efficiency.

## Requirements and Results

1. Tested both algorithms against Python's sorted output.
2. Used an unsorted dataset and a partially sorted dataset.
3. Tested empty, sorted, reverse-sorted, duplicate and single-item lists.
4. Measured execution time on identical datasets of 100, 1,000 and 3,000 items. Merge Sort was faster in the observed runs. Bubble Sort had O(n²) worst-case time and O(n) best-case time with early stopping. Merge Sort had O(n log n) time and O(n) auxiliary space. Both implementations preserved the input by returning new lists.
5. Ranked streaming content by rating, highest first, using original positions to preserve ties.

## Discussion Board Reflection

This week’s assignment helped me understand why choosing a sorting algorithm matters, especially when working with larger amounts of data. Bubble sort was easier to follow because it compared neighboring values and swapped them when needed. Merge sort took more thought because I had to understand how recursion divided the list and how the smaller lists were put back together. Breaking the process down into smaller steps made it easier to follow.

When I compared the results, both methods sorted the data correctly, but merge sort performed better as the datasets grew. Bubble sort can take O(n²) time, while merge sort takes O(n log n). Bubble sort could work for a small, nearly sorted playlist, especially with early stopping. For a streaming platform sorting thousands of recommendations, I would use merge sort. It requires additional memory, but it can preserve the order of equally rated content and allows different portions of the data to be sorted in parallel before merging. The assignment showed me that the size and condition of the data matter when deciding which algorithm to use.
