from logging import root
import tkinter as tk
from actions import ActionController
from view import View
class AppGui:
	def run(self):
		root = tk.Tk()
		root.title("Rock Paper Scissors Game")
		view = View(root) # View has `root' object via which it can send messages to MainWindow
		ActionController(view)	# ActionController has `view' object via which it can send messages to View (GUI)
		root.mainloop()


if __name__=="__main__":
	AppGui().run()
