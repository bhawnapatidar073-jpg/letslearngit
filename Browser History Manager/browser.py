# browser.py
from node import Node


class BrowserHistory:

    def __init__(self):

        # Starting of Doubly Linked List
        self.head = None

        # Last node of Doubly Linked List
        self.tail = None

        # Current page
        self.current = None

        # Stack for Back button
        self.back_stack = []

        # Stack for Forward button
        self.forward_stack = []


    # ----------------------------
    # Visit URL
    # ----------------------------
    def visit_url(self, url):

        # Create a new node
        new_node = Node(url)

        # If history is empty
        if self.head is None:

            self.head = new_node
            self.tail = new_node
            self.current = new_node

        else:

            # Save current page in Back Stack
            self.back_stack.append(self.current)

            # Connect new node with current tail
            self.tail.next = new_node
            new_node.prev = self.tail

            # Update tail
            self.tail = new_node

            # Update current page
            self.current = new_node

            # New visit means Forward history is cleared
            self.forward_stack.clear()

        print(f"\nVisited: {url}")
        # ----------------------------
# Back
# ----------------------------
def back(self):

    # No page to go back to
    if len(self.back_stack) == 0:
        print("\nNo previous page.")
        return

    # Save current page in Forward Stack
    self.forward_stack.append(self.current)

    # Move to previous page
    self.current = self.back_stack.pop()

    print(f"\nCurrent Page: {self.current.url}")


# ----------------------------
# Forward
# ----------------------------
def forward(self):

    # No page to go forward to
    if len(self.forward_stack) == 0:
        print("\nNo next page.")
        return

    # Save current page in Back Stack
    self.back_stack.append(self.current)

    # Move to next page
    self.current = self.forward_stack.pop()

    print(f"\nCurrent Page: {self.current.url}")

    # ----------------------------
# Show Current Page
# ----------------------------
def show_current_page(self):

    if self.current is None:
        print("\nNo page is currently open.")

    else:
        print("\nCurrent Page:", self.current.url)


# ----------------------------
# Show Complete History
# ----------------------------
def show_history(self):

    if self.head is None:
        print("\nHistory is Empty.")
        return

    print("\n===== Browser History =====")

    temp = self.head

    while temp is not None:

        if temp == self.current:
            print(temp.url, "<-- Current")
        else:
            print(temp.url)

        temp = temp.next


# ----------------------------
# Show Back Stack
# ----------------------------
def show_back_stack(self):

    if len(self.back_stack) == 0:
        print("\nBack Stack is Empty.")

    else:
        print("\n===== Back Stack =====")

        # Print from top of stack to bottom
        for page in reversed(self.back_stack):
            print(page.url)


# ----------------------------
# Show Forward Stack
# ----------------------------
def show_forward_stack(self):

    if len(self.forward_stack) == 0:
        print("\nForward Stack is Empty.")

    else:
        print("\n===== Forward Stack =====")

        # Print from top of stack to bottom
        for page in reversed(self.forward_stack):
            print(page.url)



            # ----------------------------
# Delete URL
# ----------------------------
def delete_url(self, url):

    # History empty
    if self.head is None:
        print("\nHistory is Empty.")
        return

    temp = self.head

    # Find the URL
    while temp is not None:

        if temp.url == url:

            # Case 1: Delete Head
            if temp == self.head:

                self.head = temp.next

                if self.head is not None:
                    self.head.prev = None
                else:
                    self.tail = None

            # Case 2: Delete Tail
            elif temp == self.tail:

                self.tail = temp.prev
                self.tail.next = None

            # Case 3: Delete Middle Node
            else:

                temp.prev.next = temp.next
                temp.next.prev = temp.prev

            # Update current page
            if self.current == temp:

                if self.tail is not None:
                    self.current = self.tail
                else:
                    self.current = None

            print(f"\n{url} Deleted Successfully.")
            return

        temp = temp.next

    print("\nURL Not Found.")

    # ----------------------------
# Clear History
# ----------------------------
def clear_history(self):

    self.head = None
    self.tail = None
    self.current = None

    self.back_stack.clear()
    self.forward_stack.clear()

    print("\nHistory Cleared Successfully.")


# ----------------------------
# Save History to File
# ----------------------------
def save_history(self):

    file = open("history.txt", "w")

    temp = self.head

    while temp is not None:

        file.write(temp.url + "\n")

        temp = temp.next

    file.close()

    print("\nHistory Saved Successfully.")


# ----------------------------
# Load History from File
# ----------------------------
def load_history(self):

    try:

        file = open("history.txt", "r")

        # Clear old history before loading
        self.clear_history()

        for line in file:

            url = line.strip()

            if url != "":
                self.visit_url(url)

        file.close()

        print("\nHistory Loaded Successfully.")

    except FileNotFoundError:

        print("\nNo Saved History Found.")

