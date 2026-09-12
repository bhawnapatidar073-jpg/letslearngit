# Node class for Doubly Linked List

class Node:
    def __init__(self, url):
        self.url = url      # Store website URL
        self.prev = None    # Previous node
        self.next = None    # Next node