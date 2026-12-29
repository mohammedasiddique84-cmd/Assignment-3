class SubsetGenerator:

    def get_subsets(self, nums: list[int]) -> list[list[int]]:

        result = [[]]

        for num in nums:
            new_subsets = []

            for subset in result:
                new_subsets.append(subset + [num])

            result.extend(new_subsets)

        return result

generator = SubsetGenerator()

nums = [1, 2, 3]

print(generator.get_subsets(nums))