import tkinter as tk
from tkinter import messagebox, font
import re

# ---------- Helper functions ----------
COMMON_PASSWORDS = {
    "password","123456","123456789","qwerty","abc123","password1","111111","123123",
    "letmein","admin","welcome","1234","iloveyou"
}

def score_password(pw: str):
    """Return (score, feedback_list, strength_label). Score 0-100."""
    if not pw:
        return 0, ["Password is empty."], "Very Weak"

    length = len(pw)
    categories = 0
    feedback = []

    # categories
    if re.search(r"[a-z]", pw): categories += 1
    if re.search(r"[A-Z]", pw): categories += 1
    if re.search(r"[0-9]", pw): categories += 1
    if re.search(r"[^A-Za-z0-9]", pw): categories += 1

    # base score from length (cap influence)
    score = min(40, length * 3)  # up to 40 points from length

    # add points for categories present
    score += categories * 12  # up to 48 points (12 * 4)

    # bonus for length + categories
    if length >= 12 and categories >= 3:
        score += 10

    # penalty for common passwords / patterns
    lowered = pw.lower()
    if lowered in COMMON_PASSWORDS:
        score = max(0, score - 40)
        feedback.append("This password is a commonly used password — avoid it.")
    # sequential or repeated chars penalty
    if re.search(r"(0123|1234|2345|3456|4567|5678|6789|abcd|qwerty)", lowered):
        score = max(0, score - 15)
        feedback.append("Avoid simple sequences like '1234' or 'abcd'.")
    if re.search(r"(.)\1\1", pw):  # repeated char 3+ times
        score = max(0, score - 10)
        feedback.append("Avoid repeating the same character several times.")

    # suggestions for improvements
    if length < 8:
        feedback.append("Make it longer (8+ characters recommended).")
    elif 8 <= length < 12:
        feedback.append("Longer passwords (12+ characters) are stronger.")
    if categories < 2:
        feedback.append("Use a mix of uppercase, lowercase, digits and symbols.")
    elif categories == 2:
        feedback.append("Add more character types (e.g., symbols or digits).")
    if re.search(r"password", lowered) or re.search(r"user|name|email", lowered):
        feedback.append("Avoid using dictionary words or personal info.")

    # Bound the score 0-100
    score = max(0, min(100, int(score)))

    # strength label
    if score < 30:
        label = "Very Weak"
    elif score < 50:
        label = "Weak"
    elif score < 70:
        label = "Moderate"
    elif score < 90:
        label = "Strong"
    else:
        label = "Very Strong"

    # if no specific feedback, give positive hint
    if not feedback:
        feedback.append("Good job — but consider increasing length for even better security.")

    return score, feedback, label

# ---------- GUI ----------
class PasswordStrengthApp:
    def __init__(self, root):
        self.root = root
        root.title("Password Strength Checker")
        root.geometry("540x360")
        root.resizable(False, False)
        root.config(bg="#f5f7fb")

        heading_font = font.Font(family="Helvetica", size=16, weight="bold")
        label_font = font.Font(family="Helvetica", size=11)

        tk.Label(root, text="Password Strength Checker", font=heading_font, bg="#f5f7fb").pack(pady=(12,6))

        frame = tk.Frame(root, bg="#f5f7fb")
        frame.pack(pady=6, padx=12, fill="x")

        tk.Label(frame, text="Enter password:", font=label_font, bg="#f5f7fb").grid(row=0, column=0, sticky="w")
        self.pw_entry = tk.Entry(frame, show="*", width=36, font=("Consolas", 12))
        self.pw_entry.grid(row=0, column=1, padx=(8,0))
        self.pw_entry.focus_set()

        show_var = tk.IntVar(value=0)
        def toggle_show():
            self.pw_entry.config(show="" if show_var.get() else "*")
        tk.Checkbutton(frame, text="Show", bg="#f5f7fb", variable=show_var, command=toggle_show).grid(row=0, column=2, padx=8)

        btn_frame = tk.Frame(root, bg="#f5f7fb")
        btn_frame.pack(pady=(6,8))
        tk.Button(btn_frame, text="Check Strength", command=self.check_strength, width=14).grid(row=0, column=0, padx=6)
        tk.Button(btn_frame, text="Clear", command=self.clear, width=10).grid(row=0, column=1, padx=6)
        tk.Button(btn_frame, text="Generate Example", command=self.show_example, width=14).grid(row=0, column=2, padx=6)

        # Strength meter (colored bar + label)
        meter_frame = tk.Frame(root, bg="#f5f7fb")
        meter_frame.pack(pady=(8,4), fill="x", padx=12)
        tk.Label(meter_frame, text="Strength:", bg="#f5f7fb", font=label_font).grid(row=0, column=0, sticky="w")
        self.str_label = tk.Label(meter_frame, text="—", bg="#f5f7fb", font=("Helvetica", 12, "bold"))
        self.str_label.grid(row=0, column=1, sticky="w", padx=(6,0))

        self.canvas = tk.Canvas(meter_frame, width=380, height=22, bg="#e6e9ef", highlightthickness=0)
        self.canvas.grid(row=1, column=0, columnspan=3, pady=8)
        # initial bar
        self.bar = self.canvas.create_rectangle(0, 0, 0, 22, fill="#d9534f", width=0)

        # Feedback area
        fb_frame = tk.Frame(root, bg="#f5f7fb")
        fb_frame.pack(padx=12, pady=(6,12), fill="both", expand=True)
        tk.Label(fb_frame, text="Feedback & Suggestions:", bg="#f5f7fb", font=label_font).pack(anchor="w")
        self.fb_text = tk.Text(fb_frame, height=6, wrap="word", font=("Arial", 10))
        self.fb_text.pack(fill="both", expand=True, pady=(4,0))
        self.fb_text.config(state="disabled")

    def check_strength(self):
        pw = self.pw_entry.get()
        score, feedback, label = score_password(pw)
        # update label
        self.str_label.config(text=f"{label} ({score}%)")
        # update bar color and width
        width = int((score / 100.0) * 380)
        # choose color
        if score < 30:
            color = "#d9534f"  # red
        elif score < 50:
            color = "#f0ad4e"  # orange
        elif score < 70:
            color = "#f7e94b"  # yellow
        elif score < 90:
            color = "#5bc0de"  # light blue
        else:
            color = "#5cb85c"  # green
        self.canvas.coords(self.bar, 0, 0, width, 22)
        self.canvas.itemconfig(self.bar, fill=color)

        # show feedback
        self.fb_text.config(state="normal")
        self.fb_text.delete("1.0", "end")
        for f in feedback:
            self.fb_text.insert("end", f"• {f}\n")
        self.fb_text.config(state="disabled")

    def clear(self):
        self.pw_entry.delete(0, "end")
        self.str_label.config(text="—")
        self.canvas.coords(self.bar, 0, 0, 0, 22)
        self.fb_text.config(state="normal")
        self.fb_text.delete("1.0", "end")
        self.fb_text.config(state="disabled")

    def show_example(self):
        # show an example strong password and copy it into entry
        example = "G7!r9#tY2pLq8"
        self.pw_entry.delete(0, "end")
        self.pw_entry.insert(0, example)
        self.check_strength()
        messagebox.showinfo("Example Generated", f"Example strong password inserted:\n\n{example}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordStrengthApp(root)
    root.mainloop()
