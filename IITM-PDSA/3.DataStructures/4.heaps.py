# Heaps are binary tree filled level by level from left to right
# the value at each node is at least as big as its children
# complexity :
# insert - O(log n)
# delete_max - O(log n)
# heapify - O(n) // if we do bottom up. if we notice, n//2 elements which are the leaf nodes already satisfy property of heap. then we go upper level and heapify that by swapping, then we go to 3rd last level and heapify that by swapping till the bottom and so on till the root. In this way, the 2nd last level required n/4 * 1 steps, the 3rd last level requires n/6 * 2 steps and so on. so overall is O(n)
# other way is to start from empty heap and insert elements one by one into the heap that would take O(nlogn) steps.
