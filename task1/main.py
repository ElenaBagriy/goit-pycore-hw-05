def caching_fibonacci() -> function:
    """
    Returns a Fibonacci function with memoization (caching).
    """
    # Dictionary used to store already computed Fibonacci values
    cache = {}

    def fibonacci(n: int) -> float:
        # If result is already in cache, return it immediately
        if n in cache:
            return cache[n]
        
        # Base case: Fibonacci of 0 is 0
        if n <= 0: 
            return 0
        
        # Base case: Fibonacci of 1 is 1
        if n == 1:
            return 1

        # Compute value recursively and store it in cache
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci

fib = caching_fibonacci()
print(fib(10)) 
print(fib(15)) 