import argparse
import sys

from .benchmark import benchmark
from .errors import AlgoPackError
from .gcd import gcd_iterative, gcd_recursive
from .generators import (
    generate_nearly_sorted,
    generate_random,
    generate_reverse,
    generate_sorted,
    generated_duplicates,
)
from .queue import Queue
from .sorting import insertion_sort, quick_sort


def build():
    parser = argparse.ArgumentParser(prog="algopack")

    subparser = parser.add_subparsers(dest="command", required=True)

    queue_parser = subparser.add_parser("queue", help="работа с очередью")
    queue_parser.set_defaults(handler=run_queue)

    gcd_parser = subparser.add_parser("gcd", help="вычисление НОД")
    gcd_parser.add_argument("a", type=int)
    gcd_parser.add_argument("b", type=int)
    gcd_parser.add_argument("--recursive")
    gcd_parser.set_defaults(handler=run_gcd)

    sort_parser = subparser.add_parser("sort", help="сортировка")
    sort_parser.add_argument("alg", choices=["insertion", "quick"])
    sort_parser.add_argument("nums", type=int, nargs="*")
    sort_parser.set_defaults(handler=run_sort)

    generate_parser = subparser.add_parser("generate", help="генерация массивов")
    generate_parser.add_argument(
        "way", choices=["random", "sorted", "reverse", "nearly_sorted", "duplicate"]
    )
    generate_parser.add_argument("n", type=int)
    generate_parser.add_argument("--seed", type=int, default=None)
    generate_parser.set_defaults(handler=run_generate)

    benchmark_parser = subparser.add_parser("benchmark", help="Сравнение сортировок")
    benchmark_parser.add_argument("--seed", type=int, default=None)
    benchmark_parser.set_defaults(handler=run_benchmark)

    return parser


def run_queue(args):
    q = Queue()

    while True:
        command = input("очередь ").split()

        if not command:
            continue

        try:
            if command[0] == "enqueue":
                if len(command) != 2:
                    print("\033[91mОшибка: нужно указать enqueue и число\033[0m")
                    continue

                q.enqueue(command[1])

            elif command[0] == "dequeue":
                print(q.dequeue())

            elif command[0] == "peek":
                print(q.peek())

            elif command[0] == "len":
                print(len(q))

            elif command[0] == "bool":
                print("очередь не пустая" if bool(q) else "очередь пустая")

            elif command[0] == "exit":
                break
            else:
                print("\033[91mОшибка: неизвестная команда\033[0m")

        except AlgoPackError as error:
            print(f"\033[1;91mОшибка: {error} \033[0m", file=sys.stderr)


def run_gcd(args):
    if args.recursive():
        print(gcd_recursive(args.a, args.b))
    else:
        print(gcd_iterative(args.a, args.b))


def run_sort(args):
    if args.alg == "insertion":
        insertion_sort(args.nums)
    else:
        quick_sort(args.nums)

    print(args.nums)


def run_generate(args):
    generators = {
        "sorted": generate_sorted,
        "random": generate_random,
        "nearly_sorted": generate_nearly_sorted,
        "reverse": generate_reverse,
        "duplicates": generated_duplicates,
    }
    print(generators[args.way](args.n, args.seed))


def run_benchmark(args):
    benchmark(args.seed)


def main(arg=None):
    args = build().parse_args(arg)

    try:
        args.handler(args)
    except AlgoPackError as error:
        print(f"\033[1;91mОшибка: {error} \033[0m", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
