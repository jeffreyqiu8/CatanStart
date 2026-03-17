"""Catan Start Generator – randomized game-start setup for 3–4 players."""

from __future__ import annotations

import random
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Augment:
    """A game augment (house-rule bonus or variant ability)."""

    name: str
    description: str


AUGMENT_POOL: list[Augment] = [
    Augment("Resource Surge", "Gain 2 of any resource on your first turn"),
    Augment("Road Builder", "Place 1 free road after initial placement"),
    Augment("Scout", "Look at the top 3 development cards"),
    Augment("Merchant", "Trade at 2:1 for any one resource type this game"),
    Augment("Fortify", "Your first settlement is immune to the robber"),
    Augment("Pioneer", "Place your second settlement on any open intersection"),
    Augment("Diplomat", "Steal 1 resource from any player once before your first turn"),
    Augment("Cartographer", "Reveal 1 hidden number token before placing"),
    Augment("Stockpile", "Start with 1 extra of each resource"),
    Augment("Inventor", "Swap 2 adjacent number tokens once before the game starts"),
    Augment("Harbor Master", "Build your first settlement on a harbor for free"),
    Augment("Alchemist", "Choose the result of your first dice roll"),
]


def validate_inputs(player_count: int, pool: list[Augment]) -> None:
    """Validate player count and augment pool size.

    Raises:
        ValueError: If player_count is not 3 or 4, or if the pool has
            fewer augments than player_count * 3.
    """
    if player_count not in (3, 4):
        raise ValueError(
            f"Invalid player count: {player_count}. Must be 3 or 4."
        )
    required = player_count * 3
    if len(pool) < required:
        raise ValueError(
            f"Insufficient augments: need at least {required} for "
            f"{player_count} players, but pool only contains {len(pool)}."
        )


def generate_augment_offers(
    player_count: int, pool: list[Augment]
) -> list[list[Augment]]:
    """Shuffle the pool and deal each player an offer of 3 augments.

    Returns a list of ``player_count`` offers, each containing exactly
    3 unique augments.  No augment appears in more than one offer.
    """
    shuffled = list(pool)
    random.shuffle(shuffled)
    return [shuffled[i * 3 : i * 3 + 3] for i in range(player_count)]


def generate_order(player_count: int) -> list[int]:
    """Return a randomly shuffled list of player numbers [1..player_count]."""
    order = list(range(1, player_count + 1))
    random.shuffle(order)
    return order


def display_results(
    offers: list[list[Augment]],
    settlement_order: list[int],
    roll_order: list[int],
) -> None:
    """Print augment offers, settlement order, and roll order to stdout."""
    print("=== Augment Offers ===")
    for i, offer in enumerate(offers, 1):
        print(f"\nPlayer {i}:")
        for aug in offer:
            print(f"  - {aug.name}: {aug.description}")

    print("\n=== Settlement Order ===")
    for pos, player in enumerate(settlement_order, 1):
        print(f"  {pos}. Player {player}")

    print("\n=== Roll Order ===")
    for pos, player in enumerate(roll_order, 1):
        print(f"  {pos}. Player {player}")


def main() -> None:
    """CLI entry point: parse args, generate setup, display results."""
    if len(sys.argv) != 2:
        print("Usage: python catan_start_generator.py <player_count>")
        sys.exit(1)

    try:
        player_count = int(sys.argv[1])
    except ValueError:
        print(f"Error: '{sys.argv[1]}' is not a valid integer.")
        sys.exit(1)

    try:
        validate_inputs(player_count, AUGMENT_POOL)
    except ValueError as exc:
        print(f"Error: {exc}")
        sys.exit(1)

    offers = generate_augment_offers(player_count, AUGMENT_POOL)
    settlement_order = generate_order(player_count)
    roll_order = generate_order(player_count)
    display_results(offers, settlement_order, roll_order)


if __name__ == "__main__":
    main()
