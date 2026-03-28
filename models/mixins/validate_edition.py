class ValidateEditionMixin:
    def _validate_edition(self, edition: str):
        if not isinstance(edition, str):
            raise TypeError("Edition should be of type str")
        if "edition" not in edition.lower():
            raise ValueError("Edition should contain the Literal: 'Edition' or 'edition'!")