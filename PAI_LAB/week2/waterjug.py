import time
import matplotlib.pyplot as plt

def Solution(cap1, cap2, target):

    visited = set()
    path = []

    times = []          
    points_loaded = []  

    start_time = time.perf_counter_ns()

    def dfs(jug1, jug2):

        if (jug1, jug2) in visited:
            return False

        visited.add((jug1, jug2))
        path.append((jug1, jug2))

        elapsed = time.perf_counter_ns() - start_time
        times.append(elapsed)
        points_loaded.append(len(path))

        if jug1 == target or jug2 == target:
            return True

        # Fill Jug 1
        if dfs(cap1, jug2):
            return True

        # Fill Jug 2
        if dfs(jug1, cap2):
            return True

        # Empty Jug 1
        if dfs(0, jug2):
            return True

        # Empty Jug 2
        if dfs(jug1, 0):
            return True

        # Transfer Jug 2 -> Jug 1
        transfer = min(jug2, cap1 - jug1)
        if dfs(jug1 + transfer, jug2 - transfer):
            return True

        # Transfer Jug 1 -> Jug 2
        transfer = min(jug1, cap2 - jug2)
        if dfs(jug1 - transfer, jug2 + transfer):
            return True

        path.pop()
        return False

    dfs(0, 0)

    if not path:
        print("No Solution is possible.")
    else:
        print("The path followed:")
        for p in path:
            print(p)

        plot_time_vs_points(times, points_loaded)


def plot_time_vs_points(times, points):

    plt.figure()
    plt.plot(times, points)

    plt.xlabel("Time (seconds)")
    plt.ylabel("Points Loaded (States)")
    plt.title("Live Representation: Time vs Points Loaded")

    plt.show()


def label_the_jugs_in_litres():

    cap1 = int(input("Enter the capacity of Jug - 1 in lits : "))
    cap2 = int(input("Enter the capacity of Jug - 2 in lits : "))
    target = int(input("Enter the target capacity of Jug - 1 in lits : "))

    Solution(cap1, cap2, target)


if __name__ == "__main__":
    label_the_jugs_in_litres()