class IOString:

    def __init__(self):
        self.string = ""

    def get_string(self, s: str) -> None:
        self.string = s

    def print_reversed_string(self) -> str:
        return self.string[::-1]

io_str = IOString()

io_str.get_string("PaceWisdom")

print(io_str.print_reversed_string())