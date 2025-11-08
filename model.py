import random

class Player:
	def __init__(self,name):
		self.name=name
		self.selection=None
	def _choose(self):
		raise NotImplementedError("Subclass require it to implement")
	def choice(self):
		self._choose()
		return self.selection
	def __str__(self):
		return f"(Name:{self.name}, Choice:{self.selection})"

class HumanPlayer(Player):
	def _choose(self):
		selection =Outcome()
		while True:
			string = input("Input your choice...")	
			if selection.isValid(string):
				self.selection=string
				break
			else:
				print(f"{string} is not a valid choice...Try Again.\n")
			
class ComputerPlayer(Player):
		
	def _choose(self):
		selection = Outcome()
		selection_list =list (selection.outcomes.keys())
		self.selection = random.choice(selection_list)

	def choice(self):
		self._choose()
		return self.selection

class Outcome:
	outcomes={"rock":"scissors","scissors":"paper","paper":"rock"}
	def isValid(self, choice):
		if choice in self.outcomes:
			return True
		else:
			return False
		
	def losesTo(self, choice):
		return self.outcomes[choice]
	
	@staticmethod
	def beats(first, second):
		first =first.lower()
		second = second.lower()
		if first==second:
			return None
		if (Outcome.outcomes[first]==second):
			return True
		else:
			return False