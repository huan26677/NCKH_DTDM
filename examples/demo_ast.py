"""Chay: python -m examples.demo_ast"""

import ast

from ast_clone import extract_top_level_functions, parse_python_source, summarize_function


SOURCE_A = '''\
def classify(x):
    if x >= 0:
        return "non-negative"
    else:
        return "negative"
'''

SOURCE_B = '''\
def classify(x):
    if not (x >= 0):
        return "negative"
    else:
        return "non-negative"
'''


def main() -> None:
    print("NHOM 10 — DEMO AST (chua co thuat toan so khop)")
    for label, source in [("A", SOURCE_A), ("B", SOURCE_B)]:
        tree = parse_python_source(source)
        functions = extract_top_level_functions(tree)
        print(f"\nMa {label}: {len(functions)} ham")
        for function in functions:
            print("Thong ke:", summarize_function(function))
            print("Cay AST:\n", ast.dump(function, indent=2, include_attributes=False))
    print("\nHai ham co cau truc if/else khac nhau; viec chuan hoa R1 se duoc nghien cuu sau.")


if __name__ == "__main__":
    main()
