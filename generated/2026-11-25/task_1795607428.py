#!/usr/bin/env python3
def calculate(expression):
    try:
        result = eval(expression)
        return result
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        expr = " ".join(sys.argv[1:])
        print(f"{expr} = {calculate(expr)}")
    else:
        print("Simple Calculator")
        print("Examples: 2 + 2, 10 * 5, 100 / 4")

