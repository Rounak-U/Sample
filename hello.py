"""A small greeting program to use as a sample commit."""


def greet(name: str = "World") -> str:
    """Return a friendly greeting."""
    return f"debam, {name}!"


if __name__ == "__main__":
    print(greet())
