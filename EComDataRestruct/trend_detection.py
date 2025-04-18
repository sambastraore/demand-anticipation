def detect_trend(values: list[int]) -> int:
    """
    Detects the trend in a list of integers.
    Returns an integer representing the weight of the trend:
    - Positive weight indicates an increasing trend.
    - Negative weight indicates a decreasing trend.
    - Zero indicates no trend or flat.
    """
    if  len(values) < 3:
        return 0
    
    if values[-1] == values[-2] == values[-3]:
        return 0
    
    trend = 0
    reversed_list = list(reversed(values))
    actual = reversed_list.pop(0)

    for value in reversed_list:
        if actual > value:
            if trend>=0:
                trend+=actual-value
            else:
                return trend
            
        if actual < value:
            if trend <= 0:
                trend-= value-actual
            else:
                return trend
        
        actual = value

    return trend
