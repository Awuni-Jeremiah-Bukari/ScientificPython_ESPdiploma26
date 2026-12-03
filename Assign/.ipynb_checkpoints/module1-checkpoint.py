
%%file "mymodule.py"
class Exercises:
    def __init__(self):
        pass

    def Ex1(self, a, b, c):
        """quadratic equation solver for real roots"""
        if a == 0:
            print("Not a quadratic equation")
            return None
        d = b**2 - 4*a*c
        if d < 0:
            print("no real roots")
        else:
            return((-b+(d)**0.5)/(2*a),((-b-(d)**0.5)/(2*a)))

    def Ex2(self, N):
        """Generate Recaman sequence up to N terms"""
        sequence = set([0])
        a0 = 0
        for i in range(1, N):
            if (a0 - i < 0) or (a0 - i in sequence):
                a0 += i
            else:
                a0 -= i
            sequence.add(a0)
        return sequence
    
    def Ex3(self, N):
        """Find all factors of a number N"""
        factors = []
        for i in range(1, int(N**0.5) + 1):
            if N % i == 0:
                factors.append((i, N // i))
        return factors

    def Ex4(self, Word):
        """Check if a word is a palindrome"""
        Word = Word.replace(" ", "").lower()
        return Word == Word[::-1]

    def Ex5(self, Word):
        """Find the most common character in a word"""
        character = max(Word, key=Word.count)
        return character, Word.count(character)
        
