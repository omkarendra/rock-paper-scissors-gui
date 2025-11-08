import tkinter as tk
from tkinter import messagebox 
from actions import ActionController 
class View:
	def __init__(self, parent):
		self.mainWindow =parent
		self.mainWindow.geometry("500x300")
		self.computer_player = "Byte"
		self.human_player ="Human Player"
		self.define_home_frame()
		self.define_play_frame()
		#self.define_player_info_frame()
		self.home_frame.pack(padx=30,pady=30)

	def define_home_frame(self):
		self.home_frame = tk.Frame(self.mainWindow)
		self.name_label = tk.Label(self.home_frame, text=f"Game on : You vs {self.computer_player}")
		self.name_label.pack(pady=20)
		# Draw buttons for Statistics, Play, Player Details with provided commands, padding
		self.draw_buttons(self.home_frame,{
			"stat":{"text":"Stat","cmd":self.player_statistics},
			"play":{"text":"Play","cmd":self.load_play_frame}
			# ,"player_info":{"text":"Player Details","cmd":self.load_player_info}
			}, padx=None, pady=10)
	
	def define_play_frame(self):
		self.play_frame = tk.Frame(self.mainWindow)
		self.status_label = tk.Label(self.play_frame, text=f"Choose one option to play")
		self.status_label.pack(pady=10)
		ac = ActionController(self)  # Create an instance of ActionController
		self.draw_buttons(self.play_frame,{
			"rock":{"text":"Rock","cmd": lambda: ac.referee("Rock"),"bg":"#F0717D","fg":"gray50","shortkey":"<r>"},
			"paper":{"text":"Paper","cmd":lambda: ac.referee("Paper"),"bg":"#8EB0D1","fg":"gray50","shortkey":"<p>"},
			"scissors":{"text":"Scissors","cmd":lambda: ac.referee("Scissors"),"bg":"#B0E0B0","fg":"gray50","shortkey":"<s>"}
			}, side="left", padx=10, pady=None)

	# def define_player_info_frame(self):
	# 	self.player_info_frame = tk.Frame(self.mainWindow)
	# 	self.entry = tk.Entry(self.player_info_frame)
	# 	self.entry.pack(pady=15)
	# 	self.entry.focus_set() # Set focus to this entry box so that user can start typing immediately
	# 	tk.Button(self.player_info_frame, text="submit",command=lambda: self.update_player_name(self.entry.get())).pack(pady=10)
	# 	self.entry.bind("<Return>", lambda event: self.update_player_name(self.entry.get())) # Bind the Enter key to submit the name

	def draw_buttons(self, window, buttons_config, side="top", padx=None, pady=None):
		for btn_key, btn_info in buttons_config.items():
			button = tk.Button(window, text=btn_info.get("text", ""), bg=btn_info.get("bg"), fg=btn_info.get("fg"), command=btn_info.get("cmd"), state=btn_info.get("state", tk.NORMAL))
			button.pack(side=side, padx=padx, pady=pady)
			setattr(self, f"{btn_key}_button", button)  # Dynamically create button attributes
			if btn_info.get("shortkey"):
				self.mainWindow.bind(btn_info.get("shortkey", ""), lambda event, cmd=btn_info.get("cmd"): cmd())  # Bind shortcut if provided
	
	def load_play_frame(self):
		self.home_frame.pack_forget() # Hide home frame
		self.play_frame.pack(padx=30,pady=30) # Show play frame
	
	def load_player_info(self):
		self.home_frame.pack_forget() # Hide home frame
		self.player_info_frame.pack(padx=30,pady=30) # Show player info frame

	def display_result(self, human_choice, computer_choice, winner):
		if winner is None:
			result_message = f"Both players chose {human_choice}. It's a tie!"
		elif winner:
			result_message = f"You chose {human_choice}, {self.computer_player} chose {computer_choice}. You win!"
		else:
			result_message = f"You chose {human_choice}, {self.computer_player} chose {computer_choice}. {self.computer_player} wins!"
		messagebox.showinfo("Game Result", result_message)	

	# def update_player_name(self,player_name):
	# 	self.name_label.config(text=f"Game on {player_name} vs {self.computer_player}")
	# 	self.human_player = player_name
	# 	self.player_info_frame.pack_forget() # Hide player info frame
	# 	self.home_frame.pack(padx=30,pady=30) # Show home frame
	# 	self.play_button.config(state="normal")
	
	def player_statistics(self):
		Statistics(self.mainWindow)	

class Statistics(tk.Toplevel):
	def __init__(self, parent):
		super().__init__(parent)
		self.title("Player Statistics is not implemented yet")
		self.geometry("400x300")
		self.parent =parent
        
