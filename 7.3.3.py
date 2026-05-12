
from math import gcd

class RationalError(ZeroDivisionError):

    def __init__(self, message="Знаменник дробу не може дорівнювати нулю"):
        super().__init__(message)


class RationalValueError(ValueError):

    def __init__(self, value):
        message = f"Некоректне значення: {value}"
        super().__init__(message)

class Rational:

    def __init__(self, n=0, d=1):

        if d == 0:
            raise RationalError()

        if not isinstance(n, int) or not isinstance(d, int):
            raise RationalValueError(f"{n}/{d}")

        div = gcd(n, d)

        self.n = n // div
        self.d = d // div

    def __str__(self):

        if self.d == 1:
            return str(self.n)

        return f"{self.n}/{self.d}"

class RationalList:

    def __init__(self):
        self.data = []

    def append(self, value):

        if not isinstance(value, Rational):
            raise RationalValueError(value)

        self.data.append(value)

    def __str__(self):
        return " ".join(str(x) for x in self.data)

rlist = RationalList()

try:

    rlist.append(Rational(3, 4))
    rlist.append(Rational(5, 2))

    rlist.append("abc")

except RationalValueError as e:
    print(e)

print(rlist)
