def wrongness(forecast, actual):
    if not forecast or not actual:
        return 0
    squared_errors = [(f - a) ** 2 for f, a in zip(forecast, actual)]
    return sum(squared_errors) / len(squared_errors)