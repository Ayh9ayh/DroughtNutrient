def normalize(value, min_val=0, max_val=1):
    value = max(min(value, max_val), min_val)
    return round((value - min_val) / (max_val - min_val + 1e-6), 3)

def confidence_percentage(a, b):
    diff = abs(a - b)
    return round(min(diff * 100, 100), 2)
