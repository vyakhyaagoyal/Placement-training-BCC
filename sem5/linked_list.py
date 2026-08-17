class Node:
    # constructor - creates memory for a single element
    def __init__(self, data):
        self.data = data  # instance variable - holds the actual value
        self.next = None  # pointer variable - points to the next node


class LinkedList:
    def __init__(self):
        self.head = None  # tracks the very first node
        self.tail = None  # tracks the very last node

    def addNodeEnd(self, value):
        new_node = Node(value)
        # BUG FIX: You checked "if new_node is None" which is always false. 
        # You need to check if the list itself is empty ("if self.head is None").
        if self.head is None:
            self.head = new_node  # BUG FIX: Used "=" instead of "-"
            self.tail = new_node
        else:
            self.tail.next = new_node  # Link old tail to the new node
            self.tail = new_node       # Move tail pointer to the new node

    # COMPLETED METHOD: Adds a node to the absolute front of the list
    def addNodeBeginning(self, value):
        new_node = Node(value)
        if self.head is None:  # If list is completely empty
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head  # Point new node to the current head
            self.head = new_node       # Move head pointer to the new node

    def displayLinkedList(self):
        # BUG FIX: Never use "self.head" to loop, or you will erase the list from memory!
        # Always use a temporary variable like "current".
        current = self.head
        while current is not None:
            print(f"| {current.data} |", end=" -> ")
            current = current.next
        print("None")  # Visual anchor showing the end of the list

    def searchNode(self, target):
        current = self.head
        while current is not None:
            if current.data == target:
                return True
            current = current.next
        return False


# --- Execution Code ---
linkedlistObj = LinkedList()

# Adding elements to the end
linkedlistObj.addNodeEnd(12)
linkedlistObj.addNodeEnd(13)
linkedlistObj.addNodeEnd(15)

# Adding 5 to the very beginning
linkedlistObj.addNodeBeginning(5)

# Searching for a node (Printing the result so you can see it in output)
found = linkedlistObj.searchNode(13)
print(f"Is 13 in the list?: {found}\n")

# Displaying the final constructed list
print("Final Linked List:")
linkedlistObj.displayLinkedList()
