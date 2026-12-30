def reorder_level(stock, demand):
    return max(demand - stock, 0)
