def insert_after(current, value):
    if current is None:
        return

    new_node = Node(value)
    new_node.next = current.next
    current.next = new_node
