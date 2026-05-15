from typing import Callable, Generator
import re


def generator_numbers(text: str) -> Generator[float]:
    """
    Extracts all numbers from a text string and yields them one by one as floats.
    """
    # Pattern matches integers and decimals (e.g. 1000, 1000.01, 1000,01)
    pattern = r"\d+(?:[,.]\d+)?"
    numbers = re.findall(pattern, text)

    for number in numbers:
        # Convert comma decimal separator to dot and change the type to float
        yield float(number.replace(",", "."))

def sum_profit(text: str, func: Callable) -> float:
    """
    Calculates the total sum of numeric values extracted from text.
    """
    return sum(func(text))


# Example usage
text = (
    "Загальний дохід працівника складається з декількох частин: "
    "1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
    )
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")
