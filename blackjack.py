import random

figures = [{'ACE': 11}, {'KING': 10}, {'QUEEN': 10}, {'JACK': 10}]
colors = ['hearts', 'spades', 'diamonds', 'clubs']

all_cards = []
user_cards = []
croupier_cards = []
user_score = 0
croupier_score = 0

def create_cards():
    """ Creates a deck of cards """
    cards = []

    for color in colors:
        for figure in figures:
            figure_name, figure_value = next(iter(figure.items()))
            cards.append({f'{figure_name} of {color}': figure_value})

        for counter in range(2, 11):
            cards.append({f'{counter} of {color}': counter})

    random.shuffle(cards)

    return cards

def init_game():
    """Initialises the game variables"""
    global all_cards
    global user_cards
    global croupier_cards
    global user_score
    global croupier_score

    all_cards = []
    user_cards = []
    croupier_cards = []
    user_score = 0
    croupier_score = 0

    all_cards = create_cards()

def start_game(again):
    """Starts the game"""
    want_play = input(f"Do you want to play a game {again}? Type 'y' or 'n'.")

    while want_play.lower() != 'y' and want_play.lower() != 'n':
        want_play = input("Wrong answer. Type 'y' or 'n'.")

    if want_play.lower() == 'y':
        print("\nWe're starting a new game!")
        print("**************************************************\n")
        return True
    else:
        print(f"You don't want to start the game {again}! Goodbye! See you next time!")
        return False

def deal_cards(cards_amount, player_cards):
    """Deals a number of cards"""
    global all_cards

    for _ in range(cards_amount):
        random_card = random.choice(all_cards)
        player_cards.append(random_card)
        all_cards.remove(random_card)

    return calculate_score(player_cards)

def calculate_score(cards):
    """Calculates the score of a cards"""
    score = 0
    for card in cards:
        card_value = next(iter(card.items()))[1]
        score += card_value

    return score

def check_score(score):
    """Checks the score of a cards is smaller than 21 and can game run"""
    if score < 21:
        return False
    else:
        return True

def check_winner():
    """Checks the winner of a game"""
    global user_score
    global croupier_score

    if user_score > 21:
        print("You lost! Croupier wins!\n")

    elif user_score == 21 or croupier_score > 21:
        print("You won! Croupier lost!\n")

    elif croupier_score > user_score:
        print("You lost! Croupier wins!\n")

    elif user_score > croupier_score:
        print("You won! Croupier lost!\n")

    elif user_score == croupier_score:
        print("Draw!\n")

def display_information(end):
    """Displays information about the game"""
    print("Your cards:")

    for card in user_cards:
        card_name, card_value = next(iter(card.items()))
        print(f'{card_name} - {card_value} points')
    print(f"Your score: {user_score} points\n")

    if not end:
        print("Croupier first card: \n")
        card_name, card_value = next(iter(croupier_cards[0].items()))
        print(f'{card_name} - {card_value} points')
    else:
        print("Croupier final cards:")
        for card in croupier_cards:
            card_name, card_value = next(iter(card.items()))
            print(f'{card_name} - {card_value} points')
        print(f"Croupier final score: {croupier_score} points")
    print('\n')


print("Welcome to the Blackjack!")

is_running = start_game('')

while is_running:
    init_game()

    user_score = deal_cards(2, user_cards)
    croupier_score = deal_cards(2, croupier_cards)

    is_end = check_score(user_score)
    display_information(is_end)

    while not is_end:                           # while player want next card or hasn't a score >= 21

        more_cards = input("Do you want to get another card? Type 'y' or 'n'. \n")

        while more_cards.lower() != 'y' and more_cards.lower() != 'n':
            more_cards = input("Wrong answer. Type 'y' or 'n'.")

        if more_cards.lower() == 'y':
            user_score = deal_cards(1, user_cards)
            is_end = check_score(user_score)
            display_information(is_end)

        else:
            is_end = True
            print("You don't want to get another card!")

    if is_end:
        if user_score < 21:
            while croupier_score < 17:
                croupier_score = deal_cards(1, croupier_cards)

        display_information(is_end)
        check_winner()

    is_running = start_game('again')
