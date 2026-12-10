import random
from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class PokerRules:
    ranks_per_suit: int
    hand_size: int
    royal_ranks: tuple[int, ...]
    ace_low_ranks: tuple[int, ...]
    four_of_a_kind: tuple[int, ...]
    full_house: tuple[int, ...]
    three_of_a_kind: tuple[int, ...]
    two_pairs: tuple[int, ...]
    one_pair: tuple[int, ...]
    combination_names: tuple[str, ...]


def draw_hand(deck: list[int], hand_size: int) -> list[int]:
    """Zieht Karten ohne Zurücklegen und verändert dabei das übergebene Deck."""
    start = len(deck) - hand_size
    for last_index in reversed(range(start, len(deck))):
        random_index = random.randrange(last_index + 1)
        deck[random_index], deck[last_index] = deck[last_index], deck[random_index]
    return deck[start:]


def card_ranks(hand: list[int], ranks_per_suit: int) -> list[int]:
    return [card % ranks_per_suit for card in hand]


def card_suits(hand: list[int], ranks_per_suit: int) -> list[int]:
    return [card // ranks_per_suit for card in hand]


def rank_counts(ranks: list[int]) -> tuple[int, ...]:
    return tuple(sorted(Counter(ranks).values(), reverse=True))


def is_straight(ranks: list[int], rules: PokerRules) -> bool:
    ordered_ranks = tuple(sorted(set(ranks)))
    if len(ordered_ranks) != rules.hand_size:
        return False

    return (
        ordered_ranks == rules.ace_low_ranks
        or ordered_ranks[-1] - ordered_ranks[0] == rules.hand_size - 1
    )


def get_combination(hand: list[int], rules: PokerRules) -> str:
    (
        royal_flush, straight_flush, four_of_a_kind, full_house, flush,
        straight, three_of_a_kind, two_pairs, one_pair, high_card,
    ) = rules.combination_names

    ranks = card_ranks(hand, rules.ranks_per_suit)
    suits = card_suits(hand, rules.ranks_per_suit)
    same_suit = len(hand) == rules.hand_size and len(set(suits)) == 1
    consecutive = is_straight(ranks, rules)
    counts = rank_counts(ranks)

    if same_suit and tuple(sorted(ranks)) == rules.royal_ranks:
        return royal_flush
    if same_suit and consecutive:
        return straight_flush
    if counts == rules.four_of_a_kind:
        return four_of_a_kind
    if counts == rules.full_house:
        return full_house
    if same_suit:
        return flush
    if consecutive:
        return straight
    if counts == rules.three_of_a_kind:
        return three_of_a_kind
    if counts == rules.two_pairs:
        return two_pairs
    if counts == rules.one_pair:
        return one_pair
    return high_card


def simulate(round_count: int, deck_size: int, rules: PokerRules) -> dict[str, int]:
    results: Counter[str] = Counter()

    for _ in range(round_count):
        deck = list(range(deck_size))
        hand = draw_hand(deck, rules.hand_size)
        results[get_combination(hand, rules)] += 1

    return dict(results)


def main() -> None:
    suit_names = ("Herz", "Karo", "Pik", "Kreuz")
    rank_names = (
        "2", "3", "4", "5", "6", "7", "8",
        "9", "10", "Bube", "Dame", "König", "Ass",
    )
    deck_size = len(suit_names) * len(rank_names)
    rules = PokerRules(
        ranks_per_suit=len(rank_names),
        hand_size=5,
        royal_ranks=(8, 9, 10, 11, 12),
        ace_low_ranks=(0, 1, 2, 3, 12),
        four_of_a_kind=(4, 1),
        full_house=(3, 2),
        three_of_a_kind=(3, 1, 1),
        two_pairs=(2, 2, 1),
        one_pair=(2, 1, 1, 1),
        combination_names=(
            "Royal Flush", "Straight Flush", "Vierling", "Full House", "Flush",
            "Straße", "Drilling", "Zwei Paare", "Ein Paar", "High Card",
        ),
    )
    status_messages = ("Simulation fehlgeschlagen", "Simulation erfolgreich")

    try:
        round_count = int(input("Anzahl der zu simulierenden Pokerspiele: "))
        if round_count <= 0:
            raise ValueError("Die Spielanzahl muss größer als 0 sein.")

        hand = draw_hand(list(range(deck_size)), rules.hand_size)
        print("Hand:")
        for rank, suit in zip(
            card_ranks(hand, rules.ranks_per_suit),
            card_suits(hand, rules.ranks_per_suit),
        ):
            print(f"{rank_names[rank]} von {suit_names[suit]}")
        print(f"Kombination: {get_combination(hand, rules)}")

        results = simulate(round_count, deck_size, rules)
        print("\nSimulationsergebnisse:")
        for combination, count in results.items():
            percentage = count / round_count * 100
            print(f"{combination}: {count} Mal - {percentage:.2f} %")

        status = status_messages[1] if sum(results.values()) == round_count else status_messages[0]
        print(status)
    except ValueError as error:
        print(f"Fehler: {error}")
    except EOFError:
        print("Es wurde keine Eingabe gelesen.")


if __name__ == "__main__":
    main()
