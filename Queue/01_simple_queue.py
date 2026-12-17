# Simple Queue using Python List
queue = []
# Enqueue
queue.append(10)
queue.append(20)
queue.append(30)
print("Queue:", queue)
# Dequeue
print("Deleted element:", queue.pop(0))
# Peek
print("Front element:", queue[0])
# Display
print("Final Queue:", queue)
