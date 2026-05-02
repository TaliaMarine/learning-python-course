def is_palindroom(tekst):
    """Waar als tekst een palindroom is (hoofdletters en spaties genegeerd)."""
    opgeschoond = tekst.replace(" ", "").lower()
    return opgeschoond == opgeschoond[::-1]


print(is_palindroom("Lepel"))          # True
print(is_palindroom("parterretrap"))   # True
print(is_palindroom("Meet systeem"))   # True (spaties worden genegeerd)
print(is_palindroom("Python"))         # False
