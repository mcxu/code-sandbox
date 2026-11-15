from collections import Counter

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        frequencies = Counter(tasks).values()
        print("frequencies:", frequencies)
        maxFreq = max(frequencies)
        print("maxFreq:", maxFreq)

        # How many tasks share that highest frequency. They occupy the last column.
        tasksWithHighestFreq = [freq == maxFreq for freq in frequencies]
        print(f"{tasksWithHighestFreq=}")
        numTasksWithHighestFreq = sum(tasksWithHighestFreq)
        print("numTasksWithHighestFreq:", numTasksWithHighestFreq)

        # (maxFreq - 1) blocks of a task x (intervals per block) to get number of intervals
        intervals = (maxFreq - 1) * (n + 1) + numTasksWithHighestFreq
        print(f"{intervals=}")
        return max(len(tasks), intervals)

    def test1(self):
        tasks = ["A", "A", "A", "B", "B", "B"]
        n = 2
        result = self.leastInterval(tasks, n)
        print(f"{result=}")

if __name__ == "__main__":
    s = Solution()
    s.test1()
