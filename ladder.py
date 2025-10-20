def my_steps(n: int) -> int:
    
    if not (1 <= n <= 25):
        raise ValueError("Incorrect input value, please stay within 1 and 25 inclusivelyl.")

    if n == 1:
        return 1

    if n == 2:
        return 2

    ways = [1, 2]

    
    for i in range(3, n + 1):
        next_way = ways[0] + ways[1]
        
        ways[0] = ways[1]

        ways[1] = next_way

    
    return ways[1]
