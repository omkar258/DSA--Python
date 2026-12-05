def delete_after(previous):
    if previous is None or previous.next is None:
        return

    previous.next = previous.next.next
