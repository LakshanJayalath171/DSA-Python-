class Queue:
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
        self.items.pop(0)

    def display(self):
        print(self.items)