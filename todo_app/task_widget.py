from PyQt5.QtWidgets import QFrame, QLabel, QPushButton, QCheckBox, QSizePolicy
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtCore import pyqtSignal,QSize
from PyQt5.QtGui import QFont, QIcon
from PyQt5 import uic



class TaskWidget(QFrame):

    completedChanged = pyqtSignal(bool)
    deleted = pyqtSignal(object)

    def __init__(self, text, date=None):
        super().__init__()

        uic.loadUi("task_widget.ui", self)

        self.lblTask = self.findChild(QLabel, "lblTask")
        self.lblDate = self.findChild(QLabel, "lblDate")
        self.delbutton = self.findChild(QPushButton, "deleteButton")
        self.star = self.findChild(QPushButton, "starButton")
        self.checkbox = self.findChild(QCheckBox, "checkBox")

        self.important = True
        self.star.setIcon(QIcon("icons/icons8-star-48.png"))
        self.star.setIconSize(QSize(24, 24))

        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        
        self.setFixedHeight(122)
        self.setFixedWidth(691)

        self.lblTask.setText(text)

        if date:
            self.lblDate.setText(date)
        else:
            self.lblDate.hide()



        self.checkbox.stateChanged.connect(self.checkbox_changed)
        self.delbutton.clicked.connect(self.delete_task)
        self.star.clicked.connect(self.toggle_star)



    def checkbox_changed(self):

        checked = self.checkbox.isChecked()

        font = self.lblTask.font()
        font.setStrikeOut(checked)
        self.lblTask.setFont(font)

        self.completedChanged.emit(checked)



    def delete_task(self):
        self.deleted.emit(self)


    def toggle_star(self):

        self.important = not self.important

        if self.important:
            self.star.setIcon(QIcon("icons/icons8-star-48.png"))
        else:
            self.star.setIcon(QIcon("icons/icons8-star-48 (1).png"))