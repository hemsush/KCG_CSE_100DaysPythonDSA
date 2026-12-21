def largest(numbers: list[int]) -> int:
    """Return the largest value in a non-empty list."""
    if not numbers:
        raise ValueError("Expected at least one number")
    best = numbers[0]
    for number in numbers:
        if number > best:
            best = number
    return best


if __name__ == "__main__":
    print("Largest number:", largest([7, 2, 9, 4]))
