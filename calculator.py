import argparse
import operator

OPERATIONS = {'+': operator.add, '-': operator.sub, '*': operator.mul, '/': operator.truediv}


def calculate(a: float, op: str, b: float) -> float:
    if op not in OPERATIONS:
        raise ValueError('Unsupported operator')
    return OPERATIONS[op](a, b)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Basic arithmetic calculator')
    parser.add_argument('a', type=float)
    parser.add_argument('op', choices=list(OPERATIONS))
    parser.add_argument('b', type=float)
    args = parser.parse_args()
    try:
        print(calculate(args.a, args.op, args.b))
    except ZeroDivisionError:
        parser.error('Cannot divide by zero')
