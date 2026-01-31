import random

figures = [{'ACE': 11}, {'KING': 10}, {'QUEEN': 10}, {'JACK': 10}]
colors = ['hearts', 'spades', 'diamonds', 'clubs']

all_cards = []
user_cards = []
croupier_cards = []
user_score = 0
croupier_score = 0

is_running = False
next_deal = False

def create_cards():
    global all_cards

    for color in colors:
        for figure in figures:
            figure_name, figure_value = next(iter(figure.items()))
            all_cards.append({f'{figure_name} of {color}': figure_value})

        for counter in range(2, 11):
            all_cards.append({f'{counter} of {color}': counter})

    random.shuffle(all_cards)
    print(all_cards)

def init_game():
    global all_cards
    global user_cards
    global croupier_cards
    global user_score
    global croupier_score
    global next_deal

    all_cards = []
    user_cards = []
    croupier_cards = []
    user_score = 0
    croupier_score = 0
    next_deal = True

    create_cards()

def start_game(again):
    want_play = input(f"Do you want to play a game {again}? Type 'y' or 'n'.")

    while want_play.lower() != 'y' and want_play.lower() != 'n':
        want_play = input("Wrong answer. Type 'y' or 'n'.")

    if want_play.lower() == 'y':
        print("We're starting a new game!")
        return True
    else:
        print(f"You don't want to start the game {again}! Goodbye! See you next time!")
        return False

def deal_cards(cards_amount, player_cards):
    global all_cards

    for i in range(cards_amount):
        random_card = random.choice(all_cards)
        player_cards.append(random_card)
        all_cards.remove(random_card)

    return count_score(player_cards)

def count_score(cards):
    score = 0
    for card in cards:
        card_value = next(iter(card.items()))[1]
        score += card_value

    return score

def check_score(score):
    if score > 21:
        print("You loose!")
        return False
    elif score == 21:
        print("You win!")
        return True


create_cards()

print("Welcome to the Blackjack!")

is_running = start_game('')

while(is_running):
    init_game()

    print("We start Blackjack!")
    user_score = deal_cards(2, user_cards)
    croupier_score = deal_cards(2, croupier_cards)

    print("Your cards: ")
    print(user_cards)
    print(f"Your score: {user_score}")
    print("Croupier cards: ")
    print(croupier_cards)
    print(f"Croupier score: {croupier_score}")

    check_score(user_score)
    check_score(croupier_score)

    while(next_deal):
        more_cards = input("Do you want to get another card? Type 'y' or 'n'.")

        while more_cards.lower() != 'y' and more_cards.lower() != 'n':
            more_cards = input("Wrong answer. Type 'y' or 'n'.")

        if more_cards.lower() == 'y':
            next_deal = True
            user_score = deal_cards(1, user_cards)

            print("Your cards: ")
            print(user_cards)
            print(f"Your score: {user_score}")
        else:
            next_deal = False
            print("You don't want to get another card!")
    is_running = start_game('again')
