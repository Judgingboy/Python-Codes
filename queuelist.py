class Myqueue:
    def __init__(self):
        self.instack=[]
        self.outstack=[]
    
    def push(self, x) -> None:
        self.instack.append(x)
    
    def pop(self) -> int:
        self.move()
        return self.outstack.pop()
    
    def peek(self) -> int:
        self.move()
        return self.outstack[-1]
    
    def empty(self) -> bool:
        if not self.instack and not self.outstack:
            return True
        return False

    def move(self):
        if not self.outstack:
            while self.instack:
                self.outstack.append(self.instack.pop())

# Your Myqueue object will be instantiated and called as such:
# obj = Myqueue()
# obj.push(x)   
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
# Example usage:
queue = Myqueue()
queue.push(1)
queue.push(2)
queue.push(3)
print(queue.peek())  # returns 1
print(queue.pop())   # returns 1
print(queue.peek())   # returns 2
print(queue.pop())   # returns 2
print(queue.empty()) # returns False

    