import argparse

UNITS = {'mm': ('length', 0.001), 'cm': ('length', 0.01), 'm': ('length', 1), 'km': ('length', 1000), 'mi': ('length', 1609.344), 'ft': ('length', 0.3048), 'g': ('mass', 0.001), 'kg': ('mass', 1), 'lb': ('mass', 0.45359237)}


def convert(value: float, source: str, target: str) -> float:
    if source not in UNITS or target not in UNITS:
        raise ValueError('Unknown unit')
    source_kind, source_factor = UNITS[source]
    target_kind, target_factor = UNITS[target]
    if source_kind != target_kind:
        raise ValueError('Units measure different quantities')
    return value * source_factor / target_factor


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Convert length and mass units')
    parser.add_argument('value', type=float)
    parser.add_argument('source', choices=UNITS)
    parser.add_argument('target', choices=UNITS)
    args = parser.parse_args()
    try:
        print(f'{convert(args.value, args.source, args.target):.8g} {args.target}')
    except ValueError as exc:
        parser.error(str(exc))
