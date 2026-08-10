from PyQt5.QtWidgets import QMainWindow, QApplication, QLabel,QFrame, QLineEdit, QPushButton, QVBoxLayout,QWidget
from PyQt5.QtCore import QDate,Qt
from PyQt5 import uic
from calendar import calDialog
from task_widget import TaskWidget
import sys


class UI(QMainWindow):
	def openCal(self):
		self.dialog = calDialog()
		self.dialog.dateSelected.connect(self.date_task)
		self.dialog.exec_()

	def __init__(self):
		super(UI, self).__init__()

		# Load the ui file
		uic.loadUi("todo_list.ui", self)

		# Define Our Widgets
		self.contentFrame = self.findChild(QFrame, "contentFrame")
		self.addTaskFram = self.findChild(QFrame, "addTaskFram")
		self.TasksFrame = self.findChild(QFrame, "TasksFrame")
		# self.CompletedFrame = self.findChild(QFrame, "CompletedFrame")
		self.lblCurrentList = self.findChild(QLabel, "lblCurrentList")
		self.taskEdit = self.findChild(QLineEdit, "lineEdit")
		self.btnDueDate = self.findChild(QPushButton, "addDatepushButton")
		self.btnAddTask = self.findChild(QPushButton, "addpushButton")
		self.datelabel = self.findChild(QLabel, "dateLabel")
		self.removeDate = self.findChild(QPushButton, "dateRemover")
		self.taskContainer = self.findChild(QWidget, "taskContainer")

		self.tasksLayout = QVBoxLayout()
		self.tasksLayout.setAlignment(Qt.AlignTop)
		self.tasksLayout.setContentsMargins(0, 0, 5, 5)
		self.tasksLayout.setSpacing(8)
		self.tasksLayout.setAlignment(Qt.AlignTop)
		self.taskContainer.setLayout(self.tasksLayout)

		self.selected_date=None

				
		self.btnAddTask.clicked.connect(self.add_task)
		self.btnDueDate.clicked.connect(self.openCal)
		self.removeDate.clicked.connect(self.remove_date)

		self.datelabel.hide()
		self.removeDate.hide()
        
		self.show()



	def add_task(self):
		task = self.taskEdit.text().strip()

		if not task:
			return

		widget = TaskWidget(task,self.selected_date)

		index = self.tasksLayout.count()

		for i in range(self.tasksLayout.count()):
			item = self.tasksLayout.itemAt(i)
			w = item.widget()

			if w and w.checkbox.isChecked():
				index = i
				break

		self.tasksLayout.insertWidget(index, widget)

		self.taskEdit.clear()
		self.datelabel.clear()
		self.removeDate.hide()
		self.btnDueDate.show()
		self.selected_date = None

		widget.completedChanged.connect(lambda checked, w=widget: self.move_task(w, checked))
		widget.deleted.connect(self.delete_task)



	def format_date(self, date):

		today = QDate.currentDate()
		tomorrow = today.addDays(1)

		if date == today:
			return f"Today {date.toString('d MMM')}"

		elif date == tomorrow:
			return f"Tomorrow {date.toString('d MMM')}"

		return date.toString("d MMM")
	


	def date_task(self,date):

		text = self.format_date(date)
		self.selected_date=text
		self.datelabel.setText(text)
		self.datelabel.show()
		self.btnDueDate.hide()
		self.removeDate.show() 

	def remove_date(self):

		self.datelabel.hide()
		self.datelabel.clear()
		self.removeDate.hide()
		self.btnDueDate.show()
		self.selected_date = None



	def move_task(self, widget, checked):

		self.tasksLayout.removeWidget(widget)

		if checked:
			self.tasksLayout.addWidget(widget)
		else:
			self.tasksLayout.insertWidget(0, widget)

	def delete_task(self, widget):
		self.tasksLayout.removeWidget(widget)
		widget.deleteLater()

app = QApplication(sys.argv)
UIWindow = UI()
app.exec_()