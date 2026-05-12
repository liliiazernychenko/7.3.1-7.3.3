class RationalValueError(ValueError):

    def __init__(self, value):
        message = f"Некоректне значення: {value}"
        super().__init__(message)
