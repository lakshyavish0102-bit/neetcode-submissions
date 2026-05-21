# Definition for a pair (if required by the platform structure)
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value

class Solution:
    def insertionSort(self, pairs: list) -> list[list]:
        states = []
        
        # An empty array or single-element array still needs to return its states
        if not pairs:
            return states

        for i in range(len(pairs)):
            j = i
            
            # Move the element pairs[j] to its correct position in the 
            # sorted left portion of the array
            while j > 0 and pairs[j - 1].key > pairs[j].key:
                # Swap the elements
                pairs[j], pairs[j - 1] = pairs[j - 1], pairs[j]
                j -= 1
                
            # Crucial step: Append a copy of the current state of the array 
            # after processing the i-th element
            states.append(list(pairs))
            
        return states
        