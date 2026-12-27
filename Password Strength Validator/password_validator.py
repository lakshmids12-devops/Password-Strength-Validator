
import tkinter as tk

# Create window
root = tk.Tk()
root.title("Password Strength Validator")
root.geometry("550x600")
root.configure(bg="#E8EAF6")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="PASSWORD STRENGTH VALIDATOR",
    font=("Arial", 17, "bold"),
    bg="#E8EAF6",
    fg="#283593"
)
title.pack(pady=25)

# Instruction
instruction = tk.Label(
    root,
    text="Enter your password:",
    font=("Arial", 13),
    bg="#E8EAF6",
    fg="#263238"
)
instruction.pack(pady=10)

# Password input frame
password_frame = tk.Frame(root, bg="#E8EAF6")
password_frame.pack(pady=10)

# Password entry
password_entry = tk.Entry(
    password_frame,
    font=("Arial", 14),
    width=25,
    show="*",
    justify="center"
)
password_entry.pack(side="left", padx=5)

# Show / Hide password function
def toggle_password():

    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        eye_button.config(text="🙈")
    else:
        password_entry.config(show="*")
        eye_button.config(text="👁")

# Eye icon button
eye_button = tk.Button(
    password_frame,
    text="👁",
    font=("Arial", 13),
    bg="#E8EAF6",
    relief="flat",
    command=toggle_password
)
eye_button.pack(side="left")

# Result label
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold"),
    bg="#E8EAF6",
    fg="#263238",
    wraplength=450,
    justify="left"
)
result_label.pack(pady=20)


# Validate password function
def validate_password():

    password = password_entry.get()
    missing = []

    if len(password) < 8:
        missing.append("Minimum 8 characters required")

    if not any(ch.isupper() for ch in password):
        missing.append("At least one uppercase letter required")

    if not any(ch.islower() for ch in password):
        missing.append("At least one lowercase letter required")

    if not any(ch.isdigit() for ch in password):
        missing.append("At least one digit required")

    if not any(not ch.isalnum() and not ch.isspace()
               for ch in password):
        missing.append("At least one special character required")

    if any(ch.isspace() for ch in password):
        missing.append("Password should not contain spaces")

    if len(missing) == 0:
        result_label.config(
            text="Password Strength: STRONG",
            fg="#2E7D32"
        )
    else:
        result_text = "Password Strength: WEAK\n\nMissing conditions:\n"

        for item in missing:
            result_text += "\n• " + item

        result_label.config(
            text=result_text,
            fg="#C62828"
        )


# Clear function
def clear_password():

    password_entry.delete(0, tk.END)
    result_label.config(text="")
    password_entry.config(show="*")
    eye_button.config(text="👁")
    password_entry.focus()


# Validate button
validate_button = tk.Button(
    root,
    text="CHECK PASSWORD",
    font=("Arial", 12, "bold"),
    bg="#3949AB",
    fg="white",
    width=25,
    height=1,
    command=validate_password
)
validate_button.pack(pady=10)

# New password button
clear_button = tk.Button(
    root,
    text="NEW PASSWORD",
    font=("Arial", 12, "bold"),
    bg="#607D8B",
    fg="white",
    width=25,
    height=1,
    command=clear_password
)
clear_button.pack(pady=10)

# Run application
root.mainloop()
