import argparse

parser = argparse.ArgumentParser(description="Test description")
parser.add_argument("name")
parser.add_argument("--shout", action="store_true")
parser.add_argument("--times", type=int, default=1)

args = parser.parse_args()
hello = f'Hello, {args.name}!'
name = hello.upper() if args.shout else hello

for _ in range(args.times):
    print(name)    