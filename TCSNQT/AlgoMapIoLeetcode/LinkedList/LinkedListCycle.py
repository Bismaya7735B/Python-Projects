from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

def create_cyclic_linked_list():
    # Create nodes
    node3 = ListNode(3)
    node2 = ListNode(2)
    node0 = ListNode(0)
    node4 = ListNode(4)

    # Connect nodes to form the cyclic structure
    node3.next = node2
    node2.next = node0
    node0.next = node4
    node4.next = node2  # This creates the cycle

    return node3  # Return the head of the linked list

def print_linked_list(head):
    current = head
    while current:
        print(current.val, end=" -> ")
        current = current.next
    print("None")

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slowPointer = head
        fastPointer = head

        while slowPointer and fastPointer and fastPointer.next:
            slowPointer = slowPointer.next
            fastPointer = fastPointer.next.next

            if slowPointer == fastPointer:
                return True
        return False

if __name__ == "__main__":
    head = create_cyclic_linked_list()
    sol = Solution()
    print("Has cycle:", sol.hasCycle(head))

