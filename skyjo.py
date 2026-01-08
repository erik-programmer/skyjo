from dataclasses import dataclass, field
from typing import List
import random


@dataclass
class Card:
    is_open: bool = False
    points: int = 0

    def __post_init__(self):
        self.points = random.randint(-2, 12)

    def print(self):
        if self.is_open:
            if self.points > 8:
                print(f"\33[1;31m{self.points:2d} \33[0m", end="")
            elif self.points > 4 and self.points < 9:
                print(f"\33[1;33m{self.points:2d} \33[0m", end="")
            elif self.points > 0 and self.points < 5:
                print(f"\33[1;32m{self.points:2d} \33[0m", end="")
            elif self.points == 0:
                print(f"\33[1;34m{self.points:2d} \33[0m", end="")
            elif self.points < 0:
                print(f"\33[1;35m{self.points:2d} \33[0m", end="")
        else:
            print(" X ", end="")


@dataclass
class Player:
    name: str
    cards: List[Card] = field(default_factory=list)

    def __post_init__(self):
        self.cards = [
            Card(),
            Card(),
            Card(),
            Card(),
            Card(),
            Card(is_open=True),
            Card(is_open=True),
            Card(),
            Card(),
            Card(),
            Card(),
            Card(),
        ]

    def open_cards(self):
        for c in self.cards:
            c.is_open = True

    def calculate_points(self):
        return sum(c.points for c in self.cards)

    def print(self):
        print(self.name + "'s turn", end="")
        for i, c in enumerate(self.cards):
            if i % 4 == 0:
                print()
            c.print()
        print()

    def round(self):
        deck = Card(is_open=True)
        print("Current card on the deck: ", end="")
        deck.print()
        print()
        print(
            "Do you want to take open card from deck (1), take a close card from deck (2) or open a card (3)?"
        )
        action = input()
        if action == "1":
            print("Which card do you want to replace (index)?")
            index = int(input())
            self.cards[index - 1] = deck
        elif action == "3":
            print("Which card do you want to open (index)?")
            index = int(input())
            self.cards[index - 1].is_open = True
        elif action == "2":
            deck = Card(is_open=True)
            deck.print()
            print()
            print("Do you want to replace a card (1) or open one of yours (2)?")
            action = input()
            if action == "1":
                print("Which card do you want to open (index)?")
                index = int(input())
                self.cards[index - 1] = deck
            elif action == "2":
                print("Which card do you want to open (index)?")
                index = int(input())
                self.cards[index - 1].is_open = True

    def are_all_cards_open(self):
        return all(c.is_open for c in self.cards)


print("Enter name of player 1:")
p1_name = input()
player1 = Player(p1_name)
print("Enter name of player 2:")
p2_name = input()
player2 = Player(p2_name)

while not player1.are_all_cards_open() and not player2.are_all_cards_open():
    player1.print()
    player1.round()
    player2.print()
    player2.round()
player1.open_cards()
player1.print()
player2.open_cards()
player2.print()
print(
    f"{player1.name} has {player1.calculate_points()} vs. {player2.name} has {player2.calculate_points()}"
)
