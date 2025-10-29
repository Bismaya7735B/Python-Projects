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

def menu():
    ll=LinkedList()
    while True:
        print("!..........................Home--Page................................!")
        print("1.Insert at beginning:\n2.Insert at end:\n3.Insert at speicific position:\n4.Delete Node:\n5.Print the list:\n6.Exit")
        ch=int(input("Enter your choice:"))

        if ch==1:
            data=int(input("Enter data to insert at beginning:"))
            ll.insert_at_beginning(data)
        elif ch==2:
            data=int(input("Enter the data to insert at end:"))
            ll.insert_at_end(data)
        elif ch==3:
            data=int(input("Enter the data to insert at specific position:"))
            position=int(input("Enter the position to insert at:"))
            ll.insert_at_position(data,position)
        elif ch==4:
            key=int(input("Enter data to delete:"))
            ll.delete_node(data)
        elif ch==5:
            ll.print_list()
        elif ch==6:
            print("..............Thanks! for using..................")
            break
        else:
            print("Invalid Choice....")

if __name__=="__main__":
    menu()