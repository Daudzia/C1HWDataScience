def multiply_one_iteration(n, m):
    return n * m

def multiply_n_iterations(n, m):
    result = 0
    iterations = 0
    for i in range(m):   # loops M times
        result = result + n
        iterations += 1
    print("Iterations used:", iterations)
    return result

n = int(input("Enter N: "))
m = int(input("Enter M: "))

print("Using 1 iteration:", multiply_one_iteration(n, m))
print("Using N iterations:", multiply_n_iterations(n, m))