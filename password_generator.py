import argparse
import secrets
import string

ALPHABET = string.ascii_letters + string.digits + '!@#$%&*+-_='


def generate_password(length: int = 20) -> str:
    if not 12 <= length <= 256:
        raise ValueError('Length must be between 12 and 256')
    return ''.join(secrets.choice(ALPHABET) for _ in range(length))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate a random password locally')
    parser.add_argument('--length', type=int, default=20)
    args = parser.parse_args()
    try:
        print(generate_password(args.length))
    except ValueError as exc:
        parser.error(str(exc))
