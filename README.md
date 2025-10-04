# 🔒 Password Strength Checker

This is a graphical user interface (GUI) application built with **Python** and **Tkinter** to analyze and visualize the strength of a given password. It provides a numerical score, a strength rating, and actionable feedback for improvement.

## ✨ Features

* **Real-time Scoring:** Calculates a strength score (0-100) based on length, character complexity, and common patterns.
* **Visual Meter:** Displays the strength score using a colored progress bar (Red to Green).
* **Strength Labels:** Categorizes the password as **Very Weak, Weak, Moderate, Strong, or Very Strong**.
* **Actionable Feedback:** Provides specific suggestions on how to improve the password (e.g., "Make it longer," "Add more character types").
* **Common Password Check:** Penalizes passwords found in a list of commonly used passwords (e.g., `password`, `123456`).
* **Password Hiding:** Includes a "Show/Hide" toggle for password entry.
* **Example Generator:** Inserts a pre-set example of a strong password for demonstration.

---

## 💻 Installation and Setup

### Prerequisites

You need **Python 3.x** installed on your system. **Tkinter** is included with standard Python installations, and no external libraries are strictly required.

### Running the Application

1.  **Save the code:** Save the provided Python code as a file named `p3.py` (or `password_checker.py`).
2.  **Run from the command line:** Open your terminal or command prompt, navigate to the directory where you saved the file, and execute:

    ```bash
    python p3.py
    ```

---

## 💡 How the Scoring Works

The `score_password` function determines strength using the following criteria, with the final score capped between 0 and 100:

1.  **Length:** Up to **40 points** based on length, with a cap on influence (e.g., 12-13 characters max out the length benefit).
2.  **Character Categories:** Up to **48 points** (12 points each) for including:
    * Lowercase letters (`a-z`)
    * Uppercase letters (`A-Z`)
    * Digits (`0-9`)
    * Symbols/Special Characters (`[^A-Za-z0-9]`)
3.  **Bonus:** **+10 points** if the password is 12+ characters long and uses 3+ categories.
4.  **Penalties:**
    * **-40 points** for being a known common password (e.g., `qwerty`).
    * **-15 points** for simple sequences (e.g., `1234`, `abcd`).
    * **-10 points** for character repetition (e.g., `aaa`).

| Score Range | Label | Color |
| :--- | :--- | :--- |
| **< 30** | Very Weak | Red |
| **30 - 49** | Weak | Orange |
| **50 - 69** | Moderate | Yellow |
| **70 - 89** | Strong | Light Blue |
| **90 - 100** | Very Strong | Green |

---

## 📸 Interface Preview

The application provides a clean interface with the following components:

* **Entry Field:** For typing or pasting the password.
* **Show Checkbox:** Toggles the visibility of the password (switches between `*` and plain text).
* **Check Strength Button:** Triggers the scoring and feedback update.
* **Clear Button:** Resets all fields.
* **Generate Example Button:** Populates the entry field with a high-strength example password (`G7!r9#tY2pLq8`).
* **Strength Meter:** The visual and text feedback area.
* **Feedback & Suggestions Box:** A multi-line text area providing specific advice for improvement.
