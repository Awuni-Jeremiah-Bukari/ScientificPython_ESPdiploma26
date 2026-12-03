
# Exercise module 


class Exercises:
    def ex1(self, a, b, c):
        """Return the real roots of a quadratic equation."""
        if a == 0:
            return None

        discriminant = b ** 2 - 4 * a * c
        if discriminant < 0:
            return None

        root = discriminant ** 0.5
        first = (-b + root) / (2 * a)
        second = (-b - root) / (2 * a)

        if discriminant == 0:
            return (first,)
        return (first, second)

    def ex2(self, n):
        """Return the first n terms of the Recaman sequence."""
        if n < 0:
            raise ValueError("n must be non-negative")

        sequence = [0]
        seen = {0}
        current = 0

        for i in range(1, n):
            candidate = current - i
            if candidate > 0 and candidate not in seen:
                current = candidate
            else:
                current = current + i
            sequence.append(current)
            seen.add(current)

        return sequence

    def ex3(self, values):
        """Sort a list in descending order without modifying the input."""
        return sorted(values, reverse=True)

    def ex4(self, first, second):
        """Return items common to both lists without duplicates."""
        return list(dict.fromkeys(item for item in first if item in second))

    def ex5(self, number):
        """Return all factor pairs of a positive integer."""
        if number < 1:
            return []

        factors = []
        for divisor in range(1, int(number ** 0.5) + 1):
            if number % divisor == 0:
                factors.append((divisor, number // divisor))
        return factors

    def ex6(self):
        """Create numbers below 1000 that are divisible by 3."""
        naive = []
        for number in range(1000):
            if number % 3 == 0:
                naive.append(number)

        comprehension = [number for number in range(1000) if number % 3 == 0]
        existing = list(range(1000))
        sliced = existing[::3]
        ranged = list(range(0, 1000, 3))
        return naive, comprehension, sliced, ranged

    def ex7(self, word):
        """Check whether text is a palindrome, ignoring spaces and case."""
        normalized = word.replace(" ", "").lower()
        return normalized == normalized[::-1]

    def ex8(self, word):
        """Return the character occurring most often and its count."""
        if not word:
            return None
        character = max(word, key=word.count)
        return character, word.count(character)

    def ex9(self, limit):
        """Return all prime numbers below or equal to limit."""
        if limit < 2:
            return []

        is_prime = [True] * (limit + 1)
        is_prime[0] = is_prime[1] = False

        for number in range(2, int(limit ** 0.5) + 1):
            if is_prime[number]:
                start = number * number
                is_prime[start:limit + 1:number] = [
                    False
                ] * (((limit - start) // number) + 1)

        return [number for number in range(limit + 1) if is_prime[number]]

