import random

img_blackjack = '''
_     _            _    _            _    
| |   | |          | |  (_)          | |   
| |__ | | __ _  ___| | ___  __ _  ___| | __
| '_  \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
| |_) | | (_| | (__|   <| | (_| | (__|   < 
|_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\
                       _/ |                
                      |__/       
'''

def create_cards():
    """ Creates a deck of cards """
    figures = [{'ACE': 11}, {'KING': 10}, {'QUEEN': 10}, {'JACK': 10}]
    colors = ['hearts', 'spades', 'diamonds', 'clubs']

    cards = []

    for color in colors:
        for figure in figures:
            figure_name, figure_value = next(iter(figure.items()))
            cards.append({f'{figure_name} of {color}': figure_value})

        for counter in range(2, 11):
            cards.append({f'{counter} of {color}': counter})

    random.shuffle(cards)

    return cards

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

def deal_cards(cards_amount, player_cards, cards_deck):
    """Deals a number of cards"""

    for _ in range(cards_amount):
        random_card = random.choice(cards_deck)
        player_cards.append(random_card)
        cards_deck.remove(random_card)

    return calculate_score(player_cards)

def calculate_score(cards):
    """Calculates the score of a cards"""
    score = 0
    for card in cards:
        card_value = next(iter(card.items()))[1]
        score += card_value

    if score > 21:
        for card in cards:
            card_value = next(iter(card.items()))[1]
            if card_value == 11:
                score -= 10
                break

    return score

def check_score(score):
    """Checks the score of a cards is smaller than 21 and can game run"""
    if score < 21:
        return False
    else:
        return True

def check_winner(u_score, c_score):
    """Checks the winner of a game"""
    if u_score > 21:
        print("You lost! Croupier wins!\n")

    elif u_score == 21 or c_score > 21:
        print("You won! Croupier lost!\n")

    elif c_score > u_score:
        print("You lost! Croupier wins!\n")

    elif u_score > c_score:
        print("You won! Croupier lost!\n")

    elif u_score == c_score:
        print("Draw!\n")

def display_information(end, u_cards, c_cards, u_score, c_score):
    """Displays information about the game"""
    print("Your cards:")

    for card in u_cards:
        card_name, card_value = next(iter(card.items()))
        print(f'{card_name} - {card_value} points')
    print(f"Your score: {u_score} points\n")

    if not end:
        print("Croupier first card: \n")
        card_name, card_value = next(iter(c_cards[0].items()))
        print(f'{card_name} - {card_value} points')
    else:
        print("Croupier final cards:")
        for card in c_cards:
            card_name, card_value = next(iter(card.items()))
            print(f'{card_name} - {card_value} points')
        print(f"Croupier final score: {c_score} points")
    print('\n')

def main():
    print("Welcome to the Blackjack!")
    print(img_blackjack)

    is_running = start_game('')

    while is_running:
        user_cards = []
        croupier_cards = []
        all_cards = create_cards()

        user_score = deal_cards(2, user_cards, all_cards)
        croupier_score = deal_cards(2, croupier_cards, all_cards)

        is_end = check_score(user_score)
        display_information(is_end, user_cards, croupier_cards, user_score, croupier_score)

        while not is_end:                           # while player want next card or hasn't a score >= 21

            more_cards = input("Do you want to get another card? Type 'y' or 'n'. \n")

            while more_cards.lower() != 'y' and more_cards.lower() != 'n':
                more_cards = input("Wrong answer. Type 'y' or 'n'.")

            if more_cards.lower() == 'y':
                user_score = deal_cards(1, user_cards, all_cards)
                is_end = check_score(user_score)
                display_information(is_end, user_cards, croupier_cards, user_score, croupier_score)

            else:
                is_end = True
                print("You don't want to get another card!")

        if is_end:
            if user_score < 21:
                while croupier_score < 17:
                    croupier_score = deal_cards(1, croupier_cards, all_cards)

            display_information(is_end, user_cards, croupier_cards, user_score, croupier_score)
            check_winner(user_score, croupier_score)

        is_running = start_game('again')

main()
