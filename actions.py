from model import ComputerPlayer, Player as cp, Outcome
class ActionController:
    def __init__(self, view):
        self.view = view
        # Additional initialization code can go here
    def referee(self, human_player_choice):
        computer_player_choice = ComputerPlayer("Byte").choice()
        print(f"human choice: {human_player_choice}, computer choice: {computer_player_choice}")
        winner = Outcome.beats(human_player_choice, computer_player_choice)
        self.view.display_result(human_player_choice, computer_player_choice, winner)
