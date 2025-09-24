class Patient:
    def __init__(self, name, urgency):
        self.name = name
        self.urgency = urgency

class MinHeap:
    def __init__(self):
        self.data = []

    def _parent(self, index):
        return (index - 1) // 2

    def _left_child(self, index):
        return 2 * index + 1

    def _right_child(self, index):
        return 2 * index + 2

    def up(self, index):
        parent_idx = self._parent(index)
        if index > 0 and self.data[index].urgency < self.data[parent_idx].urgency:
            self.data[index], self.data[parent_idx] = self.data[parent_idx], self.data[index]
            self.up(parent_idx)

    def down(self, index):
        smallest = index
        left = self._left_child(index)
        right = self._right_child(index)
        if left < len(self.data) and self.data[left].urgency < self.data[smallest].urgency:
            smallest = left
        if right < len(self.data) and self.data[right].urgency < self.data[smallest].urgency:
            smallest = right
        if smallest != index:
            self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
            self.down(smallest)

    def insert(self, patient):
        if not isinstance(patient, Patient):
            raise ValueError("Can only insert Patient objects")
        self.data.append(patient)
        self.up(len(self.data) - 1)

    def print_heap(self):
        print("Current Queue:")
        for patient in self.data:
            print("-", patient.name, " ", patient.urgency)

    def peek(self):
        if not self.data:
            raise ValueError("Heap is empty")
        return self.data[0]

    def remove_min(self):
        if not self.data:
            raise ValueError("Heap is empty")
        min_patient = self.data[0]
        self.data[0] = self.data[-1]
        self.data.pop()
        if self.data:
            self.down(0)
        return min_patient

if __name__ == "__main__":
    heap = MinHeap()
    patients = [
        Patient("Alice", 5),
        Patient("Bob", 2),
        Patient("Charlie", 8),
        Patient("Diana", 1)
    ]
    
    for p in patients:
        heap.insert(p)

    heap.print_heap()

    next_up = heap.peek()
    print("\nNext up: ", next_up.name, next_up.urgency)

    served = heap.remove_min()
    print("\nServed: ", served.name)

    heap.print_heap()

    print("\nEdge cases:")
    try:
        heap.insert("Invalid")
    except ValueError as e:
        print(e)

    try:
        empty_heap = MinHeap()
        empty_heap.peek()
    except ValueError as e:
        print(e)