from PyQt5.QtWidgets import QMainWindow, QTableWidget, QTableWidgetItem
from PyQt5 import uic
from db import get_history



class hist(QMainWindow):
	def __init__(self):
		super(hist, self).__init__()

		# Load the ui file
		uic.loadUi("history.ui", self)
		self.setWindowTitle("Translation history!") 

		# Define our widgets
		self.table = self.findChild(QTableWidget, "tableWidget")

		self.load_data()
		
		# Show The App
		self.show()


	def load_data(self):

		rows = get_history()

		self.table.setRowCount(len(rows))

		for row_number, row_data in enumerate(rows):

			for column_number, data in enumerate(row_data):

				self.table.setItem(
					row_number,
					column_number,
					QTableWidgetItem(str(data))
				)