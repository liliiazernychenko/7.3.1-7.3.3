class RationalError(ZeroDivisionError):

    def __init__(self, message="Знаменник дробу не може дорівнювати нулю"):
        super().__init__(message)
