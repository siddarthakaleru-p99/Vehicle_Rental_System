from src.models.vehicle import Vehicle


_SORT_KEY_MAP = {
    "rate": lambda v: (v.daily_rate, v.make, v.model),
    "year": lambda v: (v.year, v.daily_rate),
    "type": lambda v: (v.vehicle_type.value, v.daily_rate),
}


def sort_vehicles(vehicles, by="rate", ascending=True):
    if by not in _SORT_KEY_MAP:
        raise ValueError("Unknown sort key '%s'. Valid options: %s" % (by, list(_SORT_KEY_MAP.keys())))
    return sorted(vehicles, key=_SORT_KEY_MAP[by], reverse=not ascending)


def binary_search_by_min_rate(sorted_vehicles, min_rate):
    low, high = 0, len(sorted_vehicles) - 1
    result = None

    while low <= high:
        mid = (low + high) // 2
        if sorted_vehicles[mid].daily_rate >= min_rate:
            result = mid
            high = mid - 1
        else:
            low = mid + 1

    return sorted_vehicles[result] if result is not None else None


def binary_search_by_max_rate(sorted_vehicles, max_rate):
    low, high = 0, len(sorted_vehicles) - 1
    result = None

    while low <= high:
        mid = (low + high) // 2
        if sorted_vehicles[mid].daily_rate <= max_rate:
            result = mid
            low = mid + 1
        else:
            high = mid - 1

    return sorted_vehicles[result] if result is not None else None


def filter_by_rate_range(vehicles, min_rate, max_rate):
    if min_rate > max_rate:
        raise ValueError("min_rate cannot exceed max_rate.")

    n = len(vehicles)
    if n == 0:
        return []

    low, high = 0, n - 1
    left = n
    while low <= high:
        mid = (low + high) // 2
        if vehicles[mid].daily_rate >= min_rate:
            left = mid
            high = mid - 1
        else:
            low = mid + 1

    low, high = 0, n - 1
    right = -1
    while low <= high:
        mid = (low + high) // 2
        if vehicles[mid].daily_rate <= max_rate:
            right = mid
            low = mid + 1
        else:
            high = mid - 1

    if left > right:
        return []

    return vehicles[left: right + 1]
