import argparse
import logging
from operator import concat
import sys

from itertools import product
from math import floor

from collections import deque


def parse_input(input: list):
    result = []
    for button in input[0].split(" "):
        button = button.strip("[]")
        if '*' in button:
            result.append(('mul', int(button[1:])))
        elif '/' in button:
            result.append(('div', int(button[1:])))
        elif '->' in button:
            x = button.split('->')[0]
            y = button.split('->')[1]
            result.append(('rep', x, y))
        elif 'oct' in button:
            result.append(('oct', 0))
        elif 'bksp' in button:
            result.append(('bksp', 0))
        else:
            result.append(('app', int(button)))

    return result

def push_button(screen: str, instruction: tuple):
    match instruction[0]:
        case 'app':
            if screen == '0':
                return str(instruction[1])
            else:
                return screen + str(instruction[1])
        case 'mul':
            return str(int(screen) * instruction[1])
        case 'div':
            return str(floor(int(screen) / instruction[1]))
        case 'oct':
            return str(oct(int(screen))[2:])
        case 'bksp':
            return screen[:-1] or '0'
        case 'rep':
            return screen.replace(instruction[1], instruction[2])

def apply_sequence(screen: str, sequence: list):
    for button in sequence:
        screen = push_button(screen, button)

    return screen

def reachable(buttons):
    start = '0'
    seen = {start}
    queue = deque([start])

    while queue:
        screen = queue.popleft()
        for button in buttons:
            nxt = push_limited(screen, button)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)

    return seen

def push_limited(screen, button):
    new = push_button(screen, button)
    return new if len(new) <= 4 else screen

def solve_1(input: list) -> int:
    buttons = parse_input(input)
    logging.info(buttons)

    combinations = [list(t) for length in (1, 2, 3) for t in product(buttons, repeat=length)]

    # logging.debug(combinations)
    # logging.debug(len(combinations))  # 6 + 36 + 216 = 258

    possible_values = list()

    for combination in combinations:
        screen = '0'
        screen = apply_sequence(screen, combination)
        possible_values.append(screen)

    possible_values = set(possible_values)
    logging.debug(possible_values)

    return sum ([int(x) for x in possible_values])


def solve_2(input: list) -> int:
    buttons = parse_input(input)
    return sum(int(x) for x in reachable(buttons))


if __name__ == "__main__":
    # Parse CLI arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("-q", "--question", required=True)
    parser.add_argument("-i", "--input", required=False, default="input.txt")
    args = parser.parse_args()

    input_file = args.input
    question = args.question

    # Read input
    with open(input_file) as f:
        input = list(f.read().splitlines())

    # Set up logging
    root = logging.getLogger()
    root.setLevel(logging.DEBUG)

    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    handler.setFormatter(formatter)
    root.addHandler(handler)

    logging.info(f"Question {question} with input {input_file}")

    if question == "1":
        solution = solve_1(input)
        logging.info(f"Found solution: {solution}")
    elif question == "2":
        solution = solve_2(input)
        logging.info(f"Found solution: {solution}")
    else:
        logging.error("Select either question 1 or 2")
