class PowerCalculator:

    def pow(self, x: float, n: int) -> float:

        if n < 0:
            x = 1 / x
            n = -n

        result = 1.0

        while n > 0:
            if n % 2 == 1:
                result *= x

            x *= x
            n //= 2

        return result

calculator = PowerCalculator()

print(calculator.pow(2.0, 10))
print(calculator.pow(2.0, -2))
print(calculator.pow(3.0, 3))