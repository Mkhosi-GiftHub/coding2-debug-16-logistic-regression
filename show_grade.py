"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "85266a607c2eefca6e2a270aef93f7bd"
GRADE_HASH = "0d5941c277bce397dbe5bf22d97cb07e96f06ee31f626ad9977ad98ea2041d89"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
