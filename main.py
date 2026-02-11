import random

from model.card import Card

CARD_RANKING = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "T": 10,
    "J": 11,
    "Q": 12,
    "K": 13,
    "A": 14
}
HAND_RANKING = {
    "royal_flush": 1,
    "straight_flush": 2,
    "four_of_a_kind": 3,
    "full_house": 4,
    "flush": 5,
    "straight": 6,
    "three_of_a_kind": 7,
    "two_pair": 8,
    "pair": 9,
    "high_card": 10
}

def make_deck(suits="shdc"):
    return [Card(value, rank, suit) for value, rank in CARD_RANKING.items() for suit in suits]

def deal_cards(deck, hand_size):
    return random.sample(deck, hand_size)

def discard_from_deck(deck, cards):
    return [deck_card for deck_card in deck if deck_card not in cards]

def sort_cards(cards):
    return sorted(cards, key=lambda card: CARD_RANKING[card.rank])

def evaluate_hand(hand):
    hand_rank = "high_card"
    total_value = hand[0].rank + hand[1].rank

    if hand[0].rank == hand[1].rank:
        hand_rank = "pair"

    return hand_rank, total_value, hand

def get_pocket_hand_description(hand_tuple):
    highest_card = (hand_tuple[2])[1].rank
    hand_rank = hand_tuple[0]

    if hand_rank == HAND_RANKING["pair"]:
        return f"Pair of {highest_card}'s"

    return f"High card {highest_card} high"

def compare_hands(hand1, hand2):
    if hand1[0] > hand2[0]:
        return 1

    if hand1[0] < hand2[0]:
        return -1

    if hand1[1] > hand2[1]:
        return 1

    if hand1[1] < hand2[1]:
        return -1

    return 0


if __name__ == "__main__":
    community_cards = []
    deck = make_deck()

    pocket_hand = deal_cards(deck, 2)
    deck = discard_from_deck(deck, pocket_hand)
    rival_hand = deal_cards(deck, 2)
    deck = discard_from_deck(deck, rival_hand)

    pocket_hand_description = get_pocket_hand_description(evaluate_hand(sort_cards(pocket_hand)))
    rival_hand_description = get_pocket_hand_description(evaluate_hand(sort_cards(rival_hand)))
    print(f"{pocket_hand} - {pocket_hand_description}")

    flop = deal_cards(deck, 3)
    community_cards.extend(flop)
    print(f"""Flop

{community_cards}""")

    deal_turn = input("Deal a turn card? (y/n): ") == "y".lower()

    if deal_turn:
        turn = deal_cards(deck, 1)
        community_cards.extend(turn)
        deck = discard_from_deck(deck, [turn])
        print(f"""Turn

{community_cards}""")

    if deal_turn and input("Deal a river card? (y/n): ") == "y".lower():
        river = deal_cards(deck, 1)
        community_cards.extend(river)
        deck = discard_from_deck(deck, [river])
        print(f"""River

{community_cards}""")

    hands_evaluation = [evaluate_hand(pocket_hand), evaluate_hand(rival_hand)]

    result = compare_hands(hands_evaluation[0], hands_evaluation[1])
    result_message = ""

    if result == 1:
        result_message = "Player 1 wins!"

    if result == -1:
        result_message = "Player 2 wins!"

    if result == 0:
        result_message = "Draw!"

    print(f"""Showdown

{pocket_hand} - {pocket_hand_description} vs {rival_hand} - {rival_hand_description}
{community_cards}

{result_message}
""")
