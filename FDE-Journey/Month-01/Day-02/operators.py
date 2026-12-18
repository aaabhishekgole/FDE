"""Day 02 examples for arithmetic and comparison operators."""


def run_arithmetic_examples():
    """Execute arithmetic operations and return their results."""
    return {
        "10 + 5": 10 + 5,
        "10 - 5": 10 - 5,
        "10 * 5": 10 * 5,
        "10 / 5": 10 / 5,
        "17 // 5": 17 // 5,
        "17 % 5": 17 % 5,
        "2 ** 3": 2 ** 3,
    }


def run_comparison_examples():
    """Execute comparison operations and return their Boolean results."""
    return {
        "100 == 100": 100 == 100,
        "100 != 200": 100 != 200,
        "200 > 100": 200 > 100,
        "200 < 100": 200 < 100,
        "100 >= 100": 100 >= 100,
        "100 <= 200": 100 <= 200,
    }


def print_results(title, results):
    print(f"\n{title}")
    for expression, result in results.items():
        print(f"{expression} = {result}")


if __name__ == "__main__":
    print_results("Arithmetic operators", run_arithmetic_examples())
    print_results("Comparison operators", run_comparison_examples())

