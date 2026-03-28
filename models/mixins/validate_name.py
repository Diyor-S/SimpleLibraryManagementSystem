class ValidateNameMixin:
    def _validate_name(self, name: str):
        if not isinstance(name, str):
            raise TypeError("Name should be of type str")
        if len(name) < 3:
            raise ValueError("Should be at least 3 characters long.")