import heapq


def min_connect_cables(cables):

    if not cables or len(cables) == 1:
        return 0

    heapq.heapify(cables)
    total_cost = 0

    while len(cables) > 1:

        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        cost = first + second
        total_cost += cost

        heapq.heappush(cables, cost)

    return total_cost


if __name__ == "__main__":
    cable_lengths = [5, 9, 1, 20]

    result = min_connect_cables(cable_lengths)
    print("Мінімальні витрати на з'єднання:", result)
