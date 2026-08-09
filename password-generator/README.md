# 🔐 Password Generator

A simple and customizable **command-line password generator** built with Python.

The program allows users to generate one or multiple random passwords while choosing which types of characters should be included.

##  Features

* Generate secure random passwords
* Customize password length
* Include or exclude:

  * Uppercase letters (`A-Z`)
  * Lowercase letters (`a-z`)
  * Numbers (`0-9`)
  * Special characters (`!@#$...`)
* Generate multiple passwords at once
* Guarantees at least one character from each selected character type
* Randomly shuffles the generated password

##  Technologies

* Python
* `random`
* `string`

Both `random` and `string` are part of Python's standard library, so no external packages are required.

##  Project Structure

```text
password-generator/
│
├── main.py
└── README.md
```

## ▶ How to Run

Make sure Python is installed, then run:

```bash
python main.py
```

##  Example

```text
=== 🔐 Password Generator ===

Password length (default 12): 16
Include uppercase? (y/n, default y): y
Include lowercase? (y/n, default y): y
Include numbers?   (y/n, default y): y
Include symbols?   (y/n, default y): y
How many passwords? (default 1): 3

✅ Generated Passwords:
  1. aG7@kP2!xQ9#mL4$
  2. Z8&nT5!qW2@rY7p
  3. mK4#vP9$zR2!xL8
```

##  How It Works

The generator first builds a pool of allowed characters based on the user's choices.

It then:

1. Adds at least one character from every selected category.
2. Fills the remaining positions randomly.
3. Shuffles the characters to avoid predictable positions.
4. Returns the final password as a string.

##  Possible Improvements

* Add a graphical user interface
* Add password strength estimation
* Add clipboard support
* Add an option to exclude ambiguous characters
* Use `secrets` instead of `random` for security-sensitive password generation

##  Note

This project is intended as a simple Python practice project. For passwords used in real security-sensitive applications, Python's `secrets` module is more appropriate than `random`.

## Author

Created as a Python practice project.