#!/usr/bin/env python3
"""Smallest log timing extractor.

Reads log text on stdin, sums every took=<number>ms value, and
prints the total: as an int when it lands whole, else as the
float. Kept tiny because the brief rewards smallness, but the
regex stays explicit about the unit it hunts.
"""
import re
import sys

PATTERN = re.compile(r"took=([\d.]+)ms")


def total_ms(text):
    return sum(map(float, PATTERN.findall(text)))


def format_total(value):
    rounded = round(value, 10)
    return int(rounded) if rounded == int(rounded) else rounded


if __name__ == "__main__":
    print(format_total(total_ms(sys.stdin.read())))
