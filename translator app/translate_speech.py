from PyQt5.QtWidgets import QMainWindow, QApplication, QPushButton, QComboBox, QTextEdit, QMessageBox, QLabel, QFileDialog, QFrame
from PyQt5 import uic
import sys
import googletrans
from googletrans import Translator
import speech_recognition as sr
import pyttsx3
from history import hist
from db import save_translation
import os



class UI(QMainWindow):
    def __init__(self):
        super(UI, self).__init__()

        # Load the ui file
        uic.loadUi("translate.ui", self)
        self.setWindowTitle("Translator App!") 

        # Define our widgets
        self.t_button = self.findChild(QPushButton, "pushButton")
        self.c_button = self.findChild(QPushButton, "pushButton_2")
        self.v_button = self.findChild(QPushButton, "pushButton_volum")
        self.v2_button = self.findChild(QPushButton, "pushButton_volum2")
        self.m_button = self.findChild(QPushButton, "pushButton_mic")
        self.m2_button = self.findChild(QPushButton, "pushButton_mic2")
        self.cop_button = self.findChild(QPushButton, "pushButton_copy")
        self.his_button = self.findChild(QPushButton, "pushButton_his")

        self.detlabel = self.findChild(QLabel, "label_detect")

        self.combo_1 = self.findChild(QComboBox, "comboBox")
        self.combo_2 = self.findChild(QComboBox, "comboBox_2")

        self.text_1 = self.findChild(QTextEdit, "textEdit")
        self.text_2 = self.findChild(QTextEdit, "textEdit_2")

        self.combo_1.addItem("Auto Detect")

        # Click the buttons
        self.t_button.clicked.connect(self.translate)
        self.c_button.clicked.connect(self.clear)
        self.v_button.clicked.connect(lambda: self.speak(self.text_1.toPlainText()))
        self.v2_button.clicked.connect(lambda: self.speak(self.text_2.toPlainText()))
        self.m_button.clicked.connect(self.speech_to_text)
        self.his_button.clicked.connect(self.open_history)
        self.cop_button.clicked.connect(self.copy_translation)

        # Add languages to the combo boxes
        self.languages = googletrans.LANGUAGES

        # Convert to list
        self.language_list = list(self.languages.values())

        # Add items to combo boxes
        self.combo_1.addItems(self.language_list)
        self.combo_2.addItems(self.language_list)

        # Set default combo item
        self.combo_1.setCurrentText("Auto Detect")
        self.combo_2.setCurrentText("persian")


        self.result = None
        self.selected_file = None
        self.file_text = ""


        # Show The App
        self.show()

    def clear(self):
        #Clear the text boxes
        self.text_1.setText("")
        self.text_2.setText("")

        # Reset the combo boxes
        self.combo_1.setCurrentText("Auto Detect")
        self.combo_2.setCurrentText("persian")
        self.detlabel.setText("")



    def translate(self):
        translator = Translator()
        try:
            if self.combo_1.currentText()=="Auto Detect":
                result = translator.detect(self.text_1.toPlainText())
                print(result.lang)
                self.from_language_key = result.lang

                detected_name = self.languages[self.from_language_key]
                self.detlabel.setText(f"Detected: {detected_name}")

                # Get translated Language Key
                for key,value in self.languages.items():
                    if (value == self.combo_2.currentText()):
                        self.to_language_key = key
                        break

            else:
                self.detlabel.setText("")
                # Get Original Language Key
                for key,value in self.languages.items():
                    if (value == self.combo_1.currentText()):
                        self.from_language_key = key
                        break

                # Get translated Language Key
                for key,value in self.languages.items():
                    if (value == self.combo_2.currentText()):
                        self.to_language_key = key
                        break

            self.result = translator.translate(self.text_1.toPlainText(),src=self.from_language_key,dest=self.to_language_key)
            self.text_2.setText(self.result.text)

            save_translation(
                self.text_1.toPlainText(),
                self.result.text,
                self.from_language_key,
                self.to_language_key)


        except Exception as e:
            QMessageBox.about(self, "Translator", str(e))

    

    def speak(self, text):

        if not text:
            return
            
        engine = pyttsx3.init()

        voices = engine.getProperty("voices")
        engine.setProperty("voice", voices[0].id)

        engine.say(text)
        engine.runAndWait()

    
    def speech_to_text(self):

        recognizer = sr.Recognizer()

        try:

            with sr.Microphone() as source:
          
                self.detlabel.setText("Listening...")
                QApplication.processEvents()

                recognizer.adjust_for_ambient_noise(
                    source,
                    duration=1
                )

                audio = recognizer.listen(source)

            text = recognizer.recognize_google(
                audio
            )

            self.text_1.setText(text)

            self.detlabel.setText("Done")


        except Exception as e:

            QMessageBox.warning(
                self,
                "Speech Recognition",
                str(e)
            )

    def open_history(self):
        self.his=hist()
        self.his.show()

    

    def copy_translation(self):

        text = self.text_2.toPlainText()

        if not text:
            QMessageBox.warning(
                self,
                "Copy",
                "No translated text to copy."
            )
            return

        clipboard = QApplication.clipboard()

        clipboard.setText(text)

        QMessageBox.information(
            self,
            "Copy",
            "Text copied to clipboard."
        )
        

    def translate_file(self):

        if not self.selected_file:

            QMessageBox.warning(
                self,
                "Warning",
                "Please select a file first."
            )
            return

        try:

            if self.selected_file.endswith(".txt"):

                with open(
                    self.selected_file,
                    "r",
                    encoding="utf-8"
                ) as file:

                    self.file_text = file.read()

                QMessageBox.information(
                    self,
                    "Success",
                    "Text extracted successfully."
                )

        except Exception as e:

            QMessageBox.warning(
                self,
                "Error",
                str(e)
            )
        
# Initialize The App

# create_database()
app = QApplication(sys.argv)
UIWindow = UI()
app.exec_()