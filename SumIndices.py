class TwoSumFinder:

    def find_indices(self, numbers: list[int], target: int) -> list[int]:

        seen = {}

        for i, num in enumerate(numbers):

            complement = target - num

            if complement in seen:
                return [seen[complement], i]

            seen[num] = i

finder = TwoSumFinder()

numbers = [2, 7, 11, 15]
target = 9

print(finder.find_indices(numbers, target))