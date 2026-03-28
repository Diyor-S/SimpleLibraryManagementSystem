from models.mixins import ValidateNameMixin


class Author(ValidateNameMixin):
    def __init__(self, name: str):
        self._validate_name(name)
        
        self.name = name
