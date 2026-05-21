class DynamicArray:

    def __init__(self, capacity: int):
        # Initialize the array with a fixed capacity using None placeholders
        self.capacity = capacity
        self.size = 0
        self.arr = [None] * self.capacity

    def get(self, i: int) -> int:
        # Assume index i is valid as per constraints
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        # Assume index i is valid as per constraints
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        # If the array is full, double its capacity first
        if self.size == self.capacity:
            self.resize()
        
        # Insert the element at the current size index and increment size
        self.arr[self.size] = n
        self.size += 1

    def popback(self) -> int:
        # Assume the array is non-empty. 
        # Decrement size to soft-delete the last element and return it.
        self.size -= 1
        return self.arr[self.size]

    def resize(self) -> None:
        # Double the capacity
        self.capacity *= 2
        # Create a new larger container
        new_arr = [None] * self.capacity
        
        # Copy elements from old array to new array
        for i in range(self.size):
            new_arr[i] = self.arr[i]
            
        self.arr = new_arr

    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.capacity
        