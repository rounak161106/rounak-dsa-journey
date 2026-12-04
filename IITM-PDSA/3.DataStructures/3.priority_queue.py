# Need to maintain a collection with priorities to optimise the following operations :
# delete_max()
# insert()

# Naive approach to implement this is using normal array and for unsorted array, delete_max() takes O(n) as we have to find out the element with max priority.
# Better appraoch to use 2d array
# Let there be maximum of n priorities, we store that as a sqrt(n) * sqrt(n) matrix
# every rows of the matrix are in sorted order and we also keep track of the size of each row
# INsert operation : we take O(root(n)) to find an empty slot row and then scan the row O(root(n)) to find the correct position to inssert.
# delete_max() operation : as rows are sorted, max is at the end of each row(size-1) so the max value among these is of highest priority with O(root(n))
# Therefore finally we got something which is better than O(n). Both operations takes O(root(n)). For processing n items its O(n root(n))
