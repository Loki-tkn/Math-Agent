import sys

try:
    import sympy
except ImportError:
    print("[ERROR] SymPy is not installed. Please run: pip install sympy")
    sys.exit(1)

def solve_equation(eq_str, var_str="x"):
    """Solves a symbolic equation eq_str = 0 for var_str."""
    var = sympy.Symbol(var_str)
    # Parse equation. If '=' in string, split it
    if "=" in eq_str:
        lhs, rhs = eq_str.split("=", 1)
        expr = sympy.sympify(lhs) - sympy.sympify(rhs)
    else:
        expr = sympy.sympify(eq_str)
    
    solutions = sympy.solve(expr, var)
    return solutions

def simplify_expression(expr_str):
    """Simplifies the symbolic expression expr_str."""
    expr = sympy.sympify(expr_str)
    return sympy.simplify(expr)

def compute_derivative(expr_str, var_str="x"):
    """Computes the symbolic derivative of expr_str with respect to var_str."""
    var = sympy.Symbol(var_str)
    expr = sympy.sympify(expr_str)
    return sympy.diff(expr, var)

def compute_limit(expr_str, var_str="x", point_str="0"):
    """Computes the limit of expr_str as var_str approaches point_str."""
    var = sympy.Symbol(var_str)
    expr = sympy.sympify(expr_str)
    
    # Handle infinity point
    if point_str.lower() in ["oo", "infinity", "inf"]:
        point = sympy.oo
    elif point_str.lower() in ["-oo", "-infinity", "-inf"]:
        point = -sympy.oo
    else:
        point = sympy.sympify(point_str)
        
    return sympy.limit(expr, var, point)

def main():
    if len(sys.argv) < 3:
        print("Usage: python symbolic_math.py <command> <args...>")
        print("Commands:")
        print("  solve \"equation\" [variable]")
        print("  simplify \"expression\"")
        print("  diff \"expression\" [variable]")
        print("  limit \"expression\" [variable] [point]")
        sys.exit(1)
        
    cmd = sys.argv[1].lower()
    
    if cmd == "solve":
        var = sys.argv[3] if len(sys.argv) > 3 else "x"
        print(solve_equation(sys.argv[2], var))
    elif cmd == "simplify":
        print(simplify_expression(sys.argv[2]))
    elif cmd == "diff":
        var = sys.argv[3] if len(sys.argv) > 3 else "x"
        print(compute_derivative(sys.argv[2], var))
    elif cmd == "limit":
        var = sys.argv[3] if len(sys.argv) > 3 else "x"
        point = sys.argv[4] if len(sys.argv) > 4 else "0"
        print(compute_limit(sys.argv[2], var, point))
    else:
        print(f"Unknown command: {cmd}")
        sys.exit(1)

if __name__ == "__main__":
    main()
