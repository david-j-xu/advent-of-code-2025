import os
import click
import math
from attrs import field, define, validators
from pathlib import Path
from typing import List, Dict, Optional, Iterable, Any, Callable
from enum import Enum, auto
from functools import lru_cache
from collections import namedtuple
import logging

logger = logging.getLogger(__name__)


######################################
############# Helpers ################
######################################


def fread(
    filepath: Path, transform: Callable[[str], Any] = lambda x: x
) -> Iterable[Any]:
    logger.info(f"Reading file from {filepath}...")
    with open(filepath, "r") as f:
        lines = f.readlines()
        return map(transform, lines)


######################################
############# Solutions ##############
######################################


class Direction(Enum):
    LEFT = auto()
    RIGHT = auto()


@define
class Instruction:
    direction: Direction
    size: int = field(validator=validators.ge(0), converter=int)

    @staticmethod
    def parse_line(line: str) -> "Instruction":
        dir, size = line[0], line[1:]
        return Instruction(
            direction={
                "L": Direction.LEFT,
                "R": Direction.RIGHT,
            }[dir],
            size=size,
        )


def problem_1a(filepath: Path) -> str:
    insns = fread(filepath, Instruction.parse_line)

    val = 50
    zero_counter = 0

    for insn in insns:
        match insn.direction:
            case Direction.LEFT:
                val -= insn.size
            case Direction.RIGHT:
                val += insn.size
            case _:
                raise ValueError(f"Direction {insn.direction} not found")

        if val % 100 == 0:
            zero_counter += 1

    return str(zero_counter)


def problem_1b(filepath: Path) -> str:
    insns = fread(filepath, Instruction.parse_line)

    val = 50
    zero_counter = 0

    for insn in insns:
        match insn.direction:
            case Direction.LEFT:
                sign = -1
                pre_shift = (100 - (val % 100)) % 100
            case Direction.RIGHT:
                sign = +1
                pre_shift = val % 100
            case _:
                raise ValueError(f"Direction {insn.direction} not found")

        zero_counter += abs(insn.size + pre_shift) // 100
        val += sign * insn.size

    return str(zero_counter)


########################################
############### Harness ################
########################################

INPUTS_FOLDER = "inputs"


def get_filepath(problem: int, test: bool) -> Path:
    filename = f"{problem}{'_test' if test else ''}.txt"
    return Path(__file__).resolve().parent / INPUTS_FOLDER / filename


@click.command()
@click.option("-p", "--problem", type=int)
@click.option("-b", "--part-b", is_flag=True)
@click.option("-t", "--test-input", is_flag=True)
def main(problem: int, part_b: bool, test_input: bool):
    function_name = f"problem_{problem}{'b' if part_b else 'a'}"
    print(globals()[function_name](get_filepath(problem, test_input)))


if __name__ == "__main__":
    logging.basicConfig(
        format="[%(asctime)s - %(levelname)s]: %(message)s",
        level=logging.INFO,
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    main()
