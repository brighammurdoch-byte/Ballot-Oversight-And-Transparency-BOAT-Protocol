import random
from DeckOfCards import Card, DeckOfCards

#Calculate a hands value
def calculate_hand_value(hand):
    value = sum(card.val for card in hand)
    aces = sum(1 for card in hand if card.face == "Ace")
    while value > 21 and aces > 0:
        value -= 10
        aces -= 1
    return value

#Print a hand
def print_hand(hand, player_name):
    print(f"\n{player_name}'s hand:")
    for card in hand:
        print(card)
    print(f"Total value: {calculate_hand_value(hand)}")

#Play the game
def play_blackjack():
    print("Welcome to Blackjack!")
    deck = DeckOfCards()
    
    while True:
        #Initialize and Shuffle Deck
        print("\nDeck before shuffling:")
        deck.print_deck()
        deck.shuffle_deck()
        print("Deck after shuffling:")
        deck.print_deck()
        
        #Draw hands
        player_hand = [deck.get_card(), deck.get_card()]
        dealer_hand = [deck.get_card(), deck.get_card()]
        
        print_hand(player_hand, "Player")
        
        # Player's turn
        while calculate_hand_value(player_hand) <= 21:
            action = input("\nDo you want to 'hit'?(Y/N)").lower()
            if action == "y":
                player_hand.append(deck.get_card())
                print_hand(player_hand, "Player")
            elif action == "n":
                break
            else:
                print("Invalid input. Please enter 'Y' or 'N'.")
        
        player_value = calculate_hand_value(player_hand)
        
        if player_value > 21:
            print("\nYou busted with a score of", player_value, "! You lose!")
        else:
            # Dealer's turn
            print_hand(dealer_hand, "Dealer")
            while calculate_hand_value(dealer_hand) < 17:
                dealer_hand.append(deck.get_card())
                print("\nDealer hits:")
                print_hand(dealer_hand, "Dealer")
            
            dealer_value = calculate_hand_value(dealer_hand)
            
            if dealer_value > 21:
                print("\nDealer busted with a score of", dealer_value, "! You win!")
            elif dealer_value > player_value:
                print(f"\nDealer wins with {dealer_value} against your {player_value}! You Loose!")
            elif player_value > dealer_value:
                print(f"\nYou win with {player_value} against dealer's {dealer_value}!")
            else:
                print(f"\nIt's a tie with both at {player_value}!")
        
        play_again = input("\nWould you like to play again? (Y/N): ").lower()
        if play_again != "y":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    play_blackjack()