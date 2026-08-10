# 🌐 Translator App

A desktop translation application built with **Python and PyQt5**.

The application provides a graphical interface for translating text between multiple languages, with additional speech and history features.

## Features

###  Text Translation

* Translate text between multiple languages
* Automatic source language detection
* Select source and target languages
* Display the detected language
* Clear input and translation fields
* Uses `googletrans` for translation

###  Text-to-Speech

* Listen to the original text
* Listen to the translated text
* Uses `pyttsx3` for speech synthesis

###  Speech-to-Text

* Capture speech using the microphone
* Convert spoken language to text
* Uses the Google speech recognition service through `SpeechRecognition`

###  Translation History

* Save completed translations
* Store source and target languages
* View previous translations in a separate history window
* Display translation history in a table
* Uses SQLite for local data storage

###  Copy Translation

* Copy translated text directly to the system clipboard

## Technologies

* Python
* PyQt5
* Googletrans
* SpeechRecognition
* Pyttsx3
* SQLite
* Qt Designer

## Project Structure

```text
translator-app/
│
├── translate_speech.py
├── history.py
├── db.py
├── translations.db
│
├── translate.ui
├── history.ui
│
├── assets/
│   ├── translator.png
│   └── history.png
│
├── requirements.txt
└── README.md
```

### `translate_speech.py`

The main application file.

It handles:

* Text translation
* Language selection
* Automatic language detection
* Text-to-speech
* Speech-to-text
* Copying translations
* Opening translation history

### `history.py`

Contains the history window and loads stored translations from the database into a `QTableWidget`.

### `db.py`

Handles the local translation database, including saving and retrieving translation history.

### `translations.db`

A local SQLite database used to store translation history.

### `.ui` Files

The graphical interface is designed using **Qt Designer** and loaded by the application using PyQt5.

## Requirements

The project uses the following external Python packages:

```text
PyQt5
googletrans
SpeechRecognition
pyttsx3
PyAudio
```

The exact versions are specified in `requirements.txt`.

Modules such as `sys`, `os`, and SQLite functionality provided by Python's standard library do not need to be added to `requirements.txt`.

## Run

Start the application with:

```bash
python translate_speech.py
```

> Speech-to-text functionality requires access to a working microphone.

## Screenshots

### Translator Interface

<p align="center">
  <img src="assets/translator.png" alt="Translator App" width="300">
</p>

### Translation History

<p align="center">
  <img src="assets/history.png" alt="Translation History" width="300">
</p>

## How It Works

The application starts with the main translator interface.

The user can enter text, select the source and target languages, and translate the input. When automatic detection is selected, the application detects the source language before performing the translation.

The translated result can then be copied or converted to speech.

The application also provides microphone-based speech recognition, allowing spoken input to be converted into text.

After a translation is completed, the source text, translated text, source language, and target language are saved to a local SQLite database. The history window retrieves these records and displays them in a table.

## Concepts Practiced

This project was created to practice:

* Python
* PyQt5 GUI development
* Qt Designer
* Classes and Objects
* Signals and Slots
* API/library integration
* Language detection
* Text-to-Speech
* Speech Recognition
* SQLite database operations
* Working with multiple UI files
* File and project organization
* Clipboard operations
* Exception handling

## Future Improvements

Possible improvements include:

* Improve speech-to-text error handling
* Add more text input/output options
* Improve translation history management
* Add the ability to delete individual history records
* Add search and filtering to translation history
* Add translation history export
* Improve the visual design
* Add support for translating files

## Note

The application relies on external translation and speech-recognition services/libraries, so some features may require an active internet connection and appropriate system audio/microphone configuration.

## Author

Created as a Python and PyQt5 practice project.
