def saddle_points(matrix):
    if not matrix:
        return []
    size = len(matrix[0])
    lst = []
    if any(len(x) != size for x in matrix):
        raise ValueError("irregular matrix")
    
    for y in range(len(matrix)):
        for x in range(size):
            if all(matrix[y][x] >= n for n in matrix[y]) and all(matrix[y][x] <= n[x] for n in matrix):
                 lst.append({"row": y + 1, "column": x + 1})
    return lst