from PyQt5.QtWidgets import QPushButton, QLabel, QDialog, QCalendarWidget
from PyQt5.QtCore import QDate, pyqtSignal
from PyQt5 import uic

class calDialog(QDialog):

	dateSelected = pyqtSignal(QDate)

	def __init__(self):
		super(calDialog, self).__init__()

		# Load the ui file
		uic.loadUi("calendar.ui", self)

		# Define our widgets
		self.button = self.findChild(QPushButton, "pushButton")
		self.label = self.findChild(QLabel, "label")
		self.cal = self.findChild(QCalendarWidget, "calendarWidget")
		self.selected_date = None


        

		self.cal.selectionChanged.connect(self.grab_date)
		self.button.clicked.connect(self.accept_date)
		self.grab_date()

				
		# Show The App
		self.show()
		


	def grab_date(self):
		
		dateSelected = self.cal.selectedDate()
		
		today = QDate.currentDate()
		tomorrow = today.addDays(1)

		if dateSelected == today:
			text = f"Today {dateSelected.toString('d MMM')}"
		elif dateSelected == tomorrow:
			text = f"Tomorrow {dateSelected.toString('d MMM')}"
		else:
			text = dateSelected.toString("d MMM")
		
		self.label.setText(f"Selected date: {text}")



	def accept_date(self):
		
		self.selected_date = self.cal.selectedDate()
		self.dateSelected.emit(self.selected_date)

		self.accept()
			
