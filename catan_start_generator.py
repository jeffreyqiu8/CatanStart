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
    Augment(
        "Italians",
        "You may spend 3 of any combo of resources to build a road.",
    ),
    Augment(
        "Vikings",
        "Any settlements along the coast cost -1 of any resource to build. "
        "Gain 1 resource of any adjacent hex when a new settlement is built "
        "if it's not along the coast.",
    ),
    Augment(
        "Vietnamese",
        "Reveal this card before any players build starting settlements. "
        "You go first and choose player turn order. You are also the first "
        "to place your second settlement. When you steal cards from another "
        "player, you may look at their hand.",
    ),
    Augment(
        "Sicilians",
        "Can build roads, settlements, and cities between other player turns "
        "(before dice are rolled). Start with +1 brick.",
    ),
    Augment(
        "Portuguese",
        "May trade 4 of any combination of resources for 1 of any resource. "
        "For the cost of 3 wood and 3 ore, may upgrade a city into a "
        "feitoria, which generates 3 of each resource from adjacent hexes. "
        "This may only be done once and is worth 3 victory points. Place a "
        "settlement on top of the city to represent this.",
    ),
    Augment(
        "Persians",
        "Can build settlements (except starting settlements) within 1 "
        "intersection of other player settlements (not your own). Start "
        "with +1 wood.",
    ),
    Augment(
        "Mongols",
        "Once per turn, after rolling, you may relocate a settlement or "
        "open road to anywhere it can legally be built (must be along the "
        "same road).",
    ),
    Augment(
        "Magyars",
        "Start the game with 1 free knight card. Obtain 2 corresponding "
        "resource cards from the hex that your knights remove robbers from.",
    ),
    Augment(
        "Khmer",
        "Can build cities in a valid intersection without needing a "
        "settlement first. Doing this will only count as 1 victory point "
        "until the settlement is repaid with its normal cost (place a city "
        "on its side to represent 1 VP). Start the game with +1 wheat.",
    ),
    Augment(
        "Japanese",
        "Your second starting settlement is upgraded to a city, however, "
        "it must be placed on a shoreline.",
    ),
    Augment(
        "Incas",
        "Development cards cost -1 ore, but cannot obtain largest army.",
    ),
    Augment(
        "Huns",
        "When another player discards resources when a 7 is rolled, they "
        "must give you 2 of their discarded resources (of your choice). "
        "When you discard resources, pick an additional 2 resources to save.",
    ),
    Augment(
        "Chinese",
        "Can build 1 additional settlement after all other players have "
        "placed their settlements, but do not get starting resources or "
        "roads for any settlements.",
    ),
    Augment(
        "Britons",
        "Once per turn, can substitute any 1 resource with 1 wool when "
        "building settlements, cities, or development cards. Start the "
        "game with +1 wool.",
    ),
    Augment(
        "Phoenicians",
        "All harbor trades are at 2:1 regardless of type. Cannot build "
        "inland (all settlements must touch the coast).",
    ),
    Augment(
        "Ethiopians",
        "Whenever a number adjacent to your settlement is rolled but you "
        "don't collect (because of the robber), gain 1 resource of your "
        "choice instead.",
    ),
    Augment(
        "Koreans",
        "Once per game, cancel a dice roll and choose the result. Start "
        "with +1 ore.",
    ),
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
