A comprehensive breakdown of time complexities, underlying behaviors, and technical differences between standard `arrays`, `ArrayList`, and `LinkedList` in Java.

---

| Operation | Array | ArrayList | LinkedList | Technical Notes |
| :--- | :---: | :---: | :---: | :--- |
| **Access by Index** (`get(i)`) | **O(1)** | **O(1)** | **O(N)** | Arrays jump directly using math. `LinkedList` must crawl node-by-node. |
| **Search by Value** (contains `X`) | **O(N)** | **O(N)** | **O(N)** | Requires a linear loop scan across the data until a matching element is found. |
| **Search by Value (Sorted)** | **O(log N)** | **O(log N)** | **O(N)** | Arrays support Binary Search. `LinkedList` cannot efficiently perform it. |
| **Insert / Delete at Front** | N/A | **O(N)** | **O(1)** | `ArrayList` shifts every element right/left. `LinkedList` re-links 2 pointers. |
| **Insert / Delete at End** | N/A | **O(1)** amortized | **O(1)** | `ArrayList` is O(1) unless it triggers a resize. `LinkedList` holds a tail pointer. |
| **Insert / Delete in Middle** | N/A | **O(N)** | **O(N)** | `ArrayList` spends time shifting data. `LinkedList` spends time traversing to the spot. |

---
if we write int[] arr = {1,2,3}, array(not arraylist) is created with size 3(fixed size). if we want to create arryalist we have to create that explicitly. 


we have 2 different things, abstract data types and data structures. ADT are the interfaces which defines the behaviour and its actual implementation of that concept is called as the DS. eg. queue is an interface but its actual implementation using linked list or arrays are called data structures. so eg. of ADT are list, stack, queue. eg. of DS are Array, Linked List, Binary Search Tree, Hash Table.

## Stack
- we have push(), pop(), peek(), isEmpty(), search(element) -> searches position starting from top with 1, if not found returns -1
- if we try to `push` or `pop` and completely filled or empty stack, we get `StackOverflowException` or `StackUnderflowException` resp.
- stack is a class and not an interface in java.
- to define we write : 
``` java
Stack<Integer> stack = new Stack();
Stack<String> stack = new Stack();
Stack<Person> stack = new Stack(); // if we have a class Person and want a stack of class person type
```

## Queues
``` java
import java.util.LinkedList;
import java.util.Queue;
Queue<Integer> queue = new LinkedList<Integer>();
queue.add(5);//throws exception if queue is already full
queue.offer(5); // doesn't throw exception
queue.element(); //peeks first element. throws exception if empty
queue.peek(); // same but no exception, returns null instead
queue.remove(); //removes the top element. throw exception 
queue.poll(); //same thing as above but no exception instead null
```

## Deque
``` java
Deque<Integer> deque = new LinkedList<Integer>();
addFirst(element) – It adds an element to the head of a Deque.
removeFirst(element) – It removes an element from the head of a Deque.
getFirst() – It returns the value of the first element of a Deque.
addLast(element) – It adds an element to the end of a Deque.
removeLast(element) – It removes an element from the end of a Deque.
getLast() – It returns the value of the element from the end of the Deque.
```

## Hashing
2 ways to deal with collisions : 
1. closed hashing or linear probing - move to empty slots if current one is occupied
2. Open hashing or chaining - storing elements with same hash value as the elements of a linked list
``` java
// implementing : 
Hashtable<Integer, String> myTable = new Hashtable<>();
// usage : myTable.get(key), myTable.containsKey(key), myTable.put(key,value), myTable.remove(key), mytable.clear() which deletes all the enteries of the table
``` 
## Binary Trees & Binary Search Trees
### Properties of Binary Trees
- Maximum no. of nodes at level l of a binary tree is : 2^(l-1)
- Maximum no. of nodes in a binary tree with l levels is : 2^l - 1
- Minimum Height of a binary tree with n nodes is : log2(n+1)

### Types of binary trees : 
- Full binary tree : Every node has $0$ or $2$ children. Leaves do not have to be on the same level, and levels do not have to be filled left-to-right.
- Complete binary tree: Every level is completely filled except possibly the last, which is filled from left to right. A full tree is not automatically complete (for example, a right-heavy chain of 2-child subtrees where deeper leaves sit to the right).
- Perfect binary tree: All internal nodes have $2$ children and all leaves are at the exact same level (total nodes $= 2^h - 1$).
- Depth of a tree is the no. of edges between the root and the leaf node of the tree.

### Traversal in a tree
#### DFS
![alt text](image.png)
## Trick to solve binary tree questions and recursion :
- The trick to unlocking almost every tree problem is what people call the Recursive Leap of Faith. Instead of tracing the whole tree, just stand at the root node and act like a lazy manager:
- Handle the empty case: If node == null, there's nothing here, so return 0.
- Delegate the work: Assume findHeight(node.left) magically gives you the exact height of the left side, and findHeight(node.right) magically gives you the exact height of the right side. Don't trace how they do it—just trust them.
- Do your tiny piece of work: Take whichever side is taller (Math.max) and add 1 for yourself.