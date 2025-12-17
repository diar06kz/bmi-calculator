import math
import cmath

# ------------------ 1) Bisection ------------------
def bisection_method(f, a, b, tol=1e-10, max_iter=1000):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("Bisection needs f(a) and f(b) with opposite signs.")

    for it in range(1, max_iter + 1):
        c = (a + b) / 2.0
        fc = f(c)

        if abs(fc) < tol or (b - a) / 2.0 < tol:
            return {"method": "Bisection", "root": c, "iterations": it, "converged": True, "f(root)": fc}

        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc

    return {"method": "Bisection", "root": c, "iterations": max_iter, "converged": False, "f(root)": fc}


# ------------------ 2) Fixed-Point Iteration ------------------
def fixed_point_iteration(g, x0, f_check=None, tol=1e-10, max_iter=1000):
    x = x0
    for it in range(1, max_iter + 1):
        x_next = g(x)

        # остановка по шагу
        if abs(x_next - x) < tol:
            fx = f_check(x_next) if f_check else None
            return {"method": "Fixed-Point", "root": x_next, "iterations": it, "converged": True, "f(root)": fx}

        x = x_next

    fx = f_check(x) if f_check else None
    return {"method": "Fixed-Point", "root": x, "iterations": max_iter, "converged": False, "f(root)": fx}


# ------------------ 3) Newton-Raphson ------------------
def newton_raphson(f, df, x0, tol=1e-10, max_iter=1000):
    x = x0
    for it in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)

        if dfx == 0:
            return {"method": "Newton", "root": x, "iterations": it, "converged": False,
                    "f(root)": fx, "reason": "df(x)=0"}

        x_next = x - fx / dfx

        if abs(x_next - x) < tol or abs(fx) < tol:
            return {"method": "Newton", "root": x_next, "iterations": it, "converged": True, "f(root)": f(x_next)}

        x = x_next

    return {"method": "Newton", "root": x, "iterations": max_iter, "converged": False, "f(root)": f(x)}


# ------------------ 4) Secant ------------------
def secant_method(f, x0, x1, tol=1e-10, max_iter=1000):
    f0, f1 = f(x0), f(x1)

    for it in range(1, max_iter + 1):
        denom = (f1 - f0)
        if denom == 0:
            return {"method": "Secant", "root": x1, "iterations": it, "converged": False,
                    "f(root)": f1, "reason": "f1-f0=0"}

        x2 = x1 - f1 * (x1 - x0) / denom

        if abs(x2 - x1) < tol or abs(f(x2)) < tol:
            return {"method": "Secant", "root": x2, "iterations": it, "converged": True, "f(root)": f(x2)}

        x0, x1 = x1, x2
        f0, f1 = f1, f(x1)

    return {"method": "Secant", "root": x1, "iterations": max_iter, "converged": False, "f(root)": f(x1)}


# ------------------ 5) False Position (Regula Falsi) ------------------
def false_position_method(f, a, b, tol=1e-10, max_iter=1000):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("False Position needs f(a) and f(b) with opposite signs.")

    c = a
    fc = f(c)

    for it in range(1, max_iter + 1):
        c = (a * fb - b * fa) / (fb - fa)
        fc = f(c)

        if abs(fc) < tol:
            return {"method": "False Position", "root": c, "iterations": it, "converged": True, "f(root)": fc}

        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc

        if abs(b - a) < tol:
            return {"method": "False Position", "root": c, "iterations": it, "converged": True, "f(root)": fc}

    return {"method": "False Position", "root": c, "iterations": max_iter, "converged": False, "f(root)": fc}


# ------------------ 6) Muller ------------------
def muller_method(f, x0, x1, x2, tol=1e-10, max_iter=1000):
    x0, x1, x2 = complex(x0), complex(x1), complex(x2)

    for it in range(1, max_iter + 1):
        f0, f1, f2 = f(x0), f(x1), f(x2)

        h0 = x1 - x0
        h1 = x2 - x1
        if h0 == 0 or h1 == 0:
            return {"method": "Muller", "root": x2, "iterations": it, "converged": False, "f(root)": f2,
                    "reason": "zero step"}

        d0 = (f1 - f0) / h0
        d1 = (f2 - f1) / h1
        a = (d1 - d0) / (h1 + h0)
        b = a * h1 + d1
        c = f2

        disc = cmath.sqrt(b*b - 4*a*c)
        denom1 = b + disc
        denom2 = b - disc
        denom = denom1 if abs(denom1) > abs(denom2) else denom2

        if denom == 0:
            return {"method": "Muller", "root": x2, "iterations": it, "converged": False, "f(root)": f2,
                    "reason": "denom=0"}

        dx = -2 * c / denom
        x3 = x2 + dx

        if abs(dx) < tol or abs(f(x3)) < tol:
            root = x3
            if abs(root.imag) < 1e-12:
                root = root.real
            return {"method": "Muller", "root": root, "iterations": it, "converged": True, "f(root)": f(x3)}

        x0, x1, x2 = x1, x2, x3

    root = x2
    if abs(root.imag) < 1e-12:
        root = root.real
    return {"method": "Muller", "root": root, "iterations": max_iter, "converged": False, "f(root)": f(x2)}


# ------------------ RUN ALL METHODS ON: x - cos(x) = 0 ------------------
def print_result(res):
    root = res["root"]
    fx = res.get("f(root)", None)
    reason = res.get("reason", "")

    # красивый вывод
    print(f"\n=== {res['method']} ===")
    print("converged:", res["converged"])
    print("iterations:", res["iterations"])
    print("root:", root)
    if fx is not None:
        print("f(root):", fx)
    if reason:
        print("reason:", reason)


if __name__ == "__main__":
    f = lambda x: x - math.cos(x)
    df = lambda x: 1 + math.sin(x)          # производная для Ньютона
    g = lambda x: math.cos(x)               # для fixed-point

    # (1) Bisection needs [a,b] with sign change
    r1 = bisection_method(f, a=0.0, b=1.0, tol=1e-10)

    # (2) Fixed-point needs x0
    r2 = fixed_point_iteration(g, x0=1.0, f_check=f, tol=1e-10)

    # (3) Newton needs x0
    r3 = newton_raphson(f, df, x0=1.0, tol=1e-10)

    # (4) Secant needs x0, x1
    r4 = secant_method(f, x0=0.0, x1=1.0, tol=1e-10)

    # (5) False position needs [a,b] with sign change
    r5 = false_position_method(f, a=0.0, b=1.0, tol=1e-10)

    # (6) Muller uses complex-safe function
    fc = lambda z: z - cmath.cos(z)
    r6 = muller_method(fc, x0=0.0, x1=0.5, x2=1.0, tol=1e-10)

    for r in [r1, r2, r3, r4, r5, r6]:
        print_result(r)
