import heapq


GOAL = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]


def heuristic(state):

    distance = 0

    for i in range(3):
        for j in range(3):

            value = state[i][j]

            if value != 0:

                goal_x = (value - 1) // 3
                goal_y = (value - 1) % 3

                distance += abs(i - goal_x) + abs(j - goal_y)

    return distance


def find_zero(state):

    for i in range(3):
        for j in range(3):

            if state[i][j] == 0:
                return i, j


def neighbors(state):

    x, y = find_zero(state)

    moves = [
        (x + 1, y),
        (x - 1, y),
        (x, y + 1),
        (x, y - 1)
    ]

    result = []

    for nx, ny in moves:

        if 0 <= nx < 3 and 0 <= ny < 3:

            new_state = [row[:] for row in state]

            new_state[x][y], new_state[nx][ny] = (
                new_state[nx][ny],
                new_state[x][y]
            )

            result.append(new_state)

    return result


def astar(start):

    pq = []

    heapq.heappush(
        pq,
        (heuristic(start), 0, start)
    )

    visited = set()

    while pq:

        f, g, state = heapq.heappop(pq)

        if state == GOAL:
            return "Optimal Layout Found!"

        visited.add(str(state))

        for nxt in neighbors(state):

            if str(nxt) not in visited:

                heapq.heappush(
                    pq,
                    (g + 1 + heuristic(nxt), g + 1, nxt)
                )

    return "No Solution"


start = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
]

print(astar(start))