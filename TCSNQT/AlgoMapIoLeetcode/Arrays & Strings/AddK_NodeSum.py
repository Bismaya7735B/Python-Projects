class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def insert_at_position(self, data, position):
        new_node = Node(data)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head
        for _ in range(position - 1):
            if current is None:
                print("Position out of bounds")
                return
            current = current.next
        new_node.next = current.next
        current.next = new_node

    def delete_node(self, key):
        temp = self.head

        if temp is not None:
            if temp.data == key:
                self.head = temp.next
                temp = None
                return

        while temp is not None:
            if temp.data == key:
                break
            prev = temp
            temp = temp.next

        if temp == None:
            return

        prev.next = temp.next
        temp = None

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def add_nodes_and_insert_sum(self, k):
        current = self.head
        position = 0
        while current:
            sum_nodes = 0
            for i in range(k):
                if current:
                    sum_nodes += current.data
                    current = current.next
                    position += 1
                else:
                    break
            self.insert_at_position(sum_nodes, position)
            position += 1

def menu():
    ll = LinkedList()
    while True:
        print("\nMenu:")
        print("1. Insert at beginning")
        print("2. Insert at end")
        print("3. Insert at specific position")
        print("4. Delete a node")
        print("5. Print the list")
        print("6. Add nodes up to K and insert sum at K-th position")
        print("7. Exit")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            data = int(input("Enter data to insert at beginning: "))
            ll.insert_at_beginning(data)
        elif choice == 2:
            data = int(input("Enter data to insert at end: "))
            ll.insert_at_end(data)
        elif choice == 3:
            data = int(input("Enter data to insert: "))
            position = int(input("Enter position to insert at: "))
            ll.insert_at_position(data, position)
        elif choice == 4:
            key = int(input("Enter data to delete: "))
            ll.delete_node(key)
        elif choice == 5:
            ll.print_list()
        elif choice == 6:
            k = int(input("Enter the value of K: "))
            ll.add_nodes_and_insert_sum(k)
            ll.print_list() # Print the list after adding nodes and inserting the sum
        elif choice == 7:
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()
