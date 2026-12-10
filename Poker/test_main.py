import pytest

from main import PokerRules, card_ranks, card_suits, draw_hand, get_combination, simulate


@pytest.fixture
def rules() -> PokerRules:
    return PokerRules(
        ranks_per_suit=13,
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


def test_draw_hand(rules: PokerRules) -> None:
    deck = list(range(52))
    hand = draw_hand(deck, rules.hand_size)

    assert len(hand) == len(set(hand)) == rules.hand_size
    assert deck[-rules.hand_size:] == hand
    assert sorted(deck) == list(range(52))


def test_draw_empty_hand() -> None:
    deck = [0, 1, 2]

    assert draw_hand(deck, 0) == []
    assert deck == [0, 1, 2]


def test_card_ranks(rules: PokerRules) -> None:
    assert card_ranks([0, 13, 26, 39], rules.ranks_per_suit) == [0, 0, 0, 0]


def test_card_suits(rules: PokerRules) -> None:
    assert card_suits([0, 13, 26, 39], rules.ranks_per_suit) == [0, 1, 2, 3]


@pytest.mark.parametrize(
    ("hand", "expected"),
    [
        ([8, 9, 10, 11, 12], "Royal Flush"),
        ([0, 1, 2, 3, 12], "Straight Flush"),
        ([0, 13, 26, 39, 1], "Vierling"),
        ([0, 13, 26, 1, 14], "Full House"),
        ([0, 2, 4, 6, 8], "Flush"),
        ([0, 14, 28, 42, 4], "Straße"),
        ([0, 14, 28, 42, 12], "Straße"),
        ([0, 13, 26, 1, 2], "Drilling"),
        ([0, 13, 1, 14, 2], "Zwei Paare"),
        ([0, 13, 1, 2, 4], "Ein Paar"),
        ([0, 14, 28, 42, 5], "High Card"),
    ],
)
def test_get_combination(hand: list[int], expected: str, rules: PokerRules) -> None:
    assert get_combination(hand, rules) == expected


def test_simulate(rules: PokerRules) -> None:
    round_count = 100

    assert sum(simulate(round_count, 52, rules).values()) == round_count
