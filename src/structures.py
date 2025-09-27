from collections import deque
from typing import List, Set, Dict
import heapq

class Stack:
    pass

class Queue:
    pass

class PriorityQueue:
    def __init__(self):
        self._heapq = []
    
    def enqueue(self, item, priority):
        heapq.heappush(self._heap, (priority, item))

    def dequeue(self):
        return heapq.heappop(self._heap)[1]

    def is_empty(self):
        return len(self._heapq) == 0