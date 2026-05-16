import heapq

cables = [10, 20, 30, 25, 28, 27, 2]

# Always connect the two shortest cables to minimize total cost
def min_connection_cost(cables):
    heap = cables.copy()
    heapq.heapify(heap)
    total_cost = 0

    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)

        # Each merge adds its cost now and affects future merges via the heap.
        connection_cost = first + second
        total_cost += connection_cost
        
        heapq.heappush(heap, connection_cost)

    return total_cost

print("Minimum cost to connect all cables:", min_connection_cost(cables))
