class Stack:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        if self.items == []:
            return True

        else:
            return False

    def add(self,item):
        self.items.append(item)

    def remove(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            self.items.pop()

    def display(self):
        print(self.items)