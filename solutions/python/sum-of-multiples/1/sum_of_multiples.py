def sum_of_multiples(limit, multiples):
    multi = {
        n * i
        for n in multiples
        for i in range(1, limit)
        if n * i < limit
    }
    return sum(multi)