def derivative(x):
    return 4 * (x ** 3) - 9 * (x ** 2)

def gradient_descent(x, lr=0.01, tol=1e-5, max_iters=5000):
    for _ in range(max_iters):
        der = derivative(x)
        if abs(der) < tol:
            break
        x = x - lr * der
    return x

def find_treasure(start_x: float) -> float:
    x = gradient_descent(start_x)
    if abs(x) < 0.2:
        x = gradient_descent(0.1)
    return x