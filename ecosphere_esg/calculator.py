def divide_bill(total_amount: float, num_people: int) -> float:
    if num_people <= 0:
        raise ValueError("Number of people must be positive")
    return round(total_amount / num_people, 2)
