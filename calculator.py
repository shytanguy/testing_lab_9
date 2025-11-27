class Calculator:
    def add(self, a, b):
        return a + b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed")
        return a / b

    def is_prime_number(self, number: int) -> bool:
        if number <= 1:
            return False
        if number == 2:
            return True
        if number % 2 == 0:
            return False

        limit = int(number ** 0.5) + 1
        for i in range(3, limit, 2):
            if number % i == 0:
                return False

        return True
