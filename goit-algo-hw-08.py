import heapq

# Для мінімізації сумарної вартості з’єднання доцільно на кожному кроці об’єднувати два найкоротші кабелі.
# Щоб ефективно знаходити найменші елементи, використаємо мінімальну купу (min heap).

def min_cost_to_connect_cables(cables):
    heapq.heapify(cables)
    total_cost = 0

    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        cost = first + second
        total_cost += cost
        heapq.heappush(cables, cost)

    return total_cost


cables = [8, 4, 6, 12]
print("Мінімальна вартість:", min_cost_to_connect_cables(cables))

# Спочатку об’єднуються два найкоротші кабелі 4 і 6 з вартістю 10.
# Далі новий кабель довжини 10 об’єднується з 8 (18), а потім 18 з 12 (30), сумарна вартість становить 58.
