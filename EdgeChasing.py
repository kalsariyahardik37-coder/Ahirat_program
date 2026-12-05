class EdgeChasing:

    wait = [
        [0, 1, 0],
        [0, 0, 1],
        [1, 0, 0]
    ]

    @staticmethod
    def chase(start, current, seen):

        for next in range(3):

            if EdgeChasing.wait[current][next] == 1:

                print(f"Probe: P{start} -> P{current} -> P{next}")

                if next == start:
                    return True

                if not seen[next]:
                    seen[next] = True

                    if EdgeChasing.chase(start, next, seen):
                        return True

        return False

    @staticmethod
    def main():

        seen = [False] * 3
        seen[0] = True

        if EdgeChasing.chase(0, 0, seen):
            print("Deadlock detected: cycle found")
        else:
            print("No deadlock detected")


EdgeChasing.main()