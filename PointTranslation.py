class CoordinateNormalizer:

    def __init__(self, coordinates: list[tuple[int, int]]):
        self.coordinates = coordinates

    def normalize(self) -> list[tuple[int, int]]:

        min_x = min(point[0] for point in self.coordinates)
        min_y = min(point[1] for point in self.coordinates)

        return [
            (x - min_x, y - min_y)
            for x, y in self.coordinates
        ]


coordinates = [(-3, -2), (1, 4), (-1, 2)]

normalizer = CoordinateNormalizer(coordinates)

print(normalizer.normalize())