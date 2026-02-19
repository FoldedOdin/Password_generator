"""Tkinter UI entry point for the password generator application."""
from __future__ import annotations

from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk

from password_generator import (
    build_charset_from_toggles,
    generate_password,
    validate_password_policy,
)


class PasswordGeneratorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Password Generator")
        self.root.geometry("720x500")
        self.root.minsize(640, 460)

        self.length_var = tk.IntVar(value=16)
        self.include_lowercase_var = tk.BooleanVar(value=True)
        self.include_uppercase_var = tk.BooleanVar(value=True)
        self.include_digits_var = tk.BooleanVar(value=True)
        self.include_symbols_var = tk.BooleanVar(value=False)
        self.show_password_var = tk.BooleanVar(value=False)
        self.password_var = tk.StringVar(value="")
        self.status_var = tk.StringVar(value="Ready")

        self.password_entry: ttk.Entry
        self.history_listbox: tk.Listbox

        self._build_layout()
        self._toggle_password_visibility()

    def _build_layout(self) -> None:
        container = ttk.Frame(self.root, padding=16)
        container.pack(fill=tk.BOTH, expand=True)
        container.columnconfigure(0, weight=1)
        container.rowconfigure(3, weight=1)

        controls_frame = ttk.LabelFrame(container, text="Password Settings", padding=12)
        controls_frame.grid(row=0, column=0, sticky="ew")
        controls_frame.columnconfigure(6, weight=1)

        ttk.Label(controls_frame, text="Length (8-64):").grid(
            row=0, column=0, sticky="w", padx=(0, 8)
        )
        length_spinbox = ttk.Spinbox(
            controls_frame,
            from_=8,
            to=64,
            textvariable=self.length_var,
            width=6,
            justify="center",
        )
        length_spinbox.grid(row=0, column=1, sticky="w")

        ttk.Checkbutton(
            controls_frame, text="Lowercase", variable=self.include_lowercase_var
        ).grid(row=1, column=0, sticky="w", pady=(10, 0))
        ttk.Checkbutton(
            controls_frame, text="Uppercase", variable=self.include_uppercase_var
        ).grid(row=1, column=1, sticky="w", pady=(10, 0))
        ttk.Checkbutton(controls_frame, text="Digits", variable=self.include_digits_var).grid(
            row=1, column=2, sticky="w", pady=(10, 0)
        )
        ttk.Checkbutton(
            controls_frame, text="Symbols", variable=self.include_symbols_var
        ).grid(row=1, column=3, sticky="w", pady=(10, 0))

        actions_frame = ttk.Frame(container)
        actions_frame.grid(row=1, column=0, sticky="ew", pady=(12, 0))
        actions_frame.columnconfigure(4, weight=1)

        ttk.Button(actions_frame, text="Generate Password", command=self._generate).grid(
            row=0, column=0, sticky="w"
        )
        ttk.Button(actions_frame, text="Copy", command=self._copy_password).grid(
            row=0, column=1, sticky="w", padx=(8, 0)
        )
        ttk.Checkbutton(
            actions_frame,
            text="Show Password",
            variable=self.show_password_var,
            command=self._toggle_password_visibility,
        ).grid(row=0, column=2, sticky="w", padx=(16, 0))
        ttk.Button(actions_frame, text="Clear History", command=self._clear_history).grid(
            row=0, column=3, sticky="w", padx=(8, 0)
        )

        output_frame = ttk.LabelFrame(container, text="Generated Password", padding=12)
        output_frame.grid(row=2, column=0, sticky="ew", pady=(12, 0))
        output_frame.columnconfigure(0, weight=1)

        self.password_entry = ttk.Entry(
            output_frame,
            textvariable=self.password_var,
            font=("Consolas", 13),
            state="readonly",
        )
        self.password_entry.grid(row=0, column=0, sticky="ew")

        history_frame = ttk.LabelFrame(container, text="Generation History", padding=12)
        history_frame.grid(row=3, column=0, sticky="nsew", pady=(12, 0))
        history_frame.columnconfigure(0, weight=1)
        history_frame.rowconfigure(0, weight=1)

        self.history_listbox = tk.Listbox(
            history_frame,
            font=("Consolas", 10),
            activestyle="none",
        )
        self.history_listbox.grid(row=0, column=0, sticky="nsew")

        history_scrollbar = ttk.Scrollbar(
            history_frame, orient=tk.VERTICAL, command=self.history_listbox.yview
        )
        history_scrollbar.grid(row=0, column=1, sticky="ns")
        self.history_listbox.configure(yscrollcommand=history_scrollbar.set)

        status_bar = ttk.Label(container, textvariable=self.status_var, anchor="w")
        status_bar.grid(row=4, column=0, sticky="ew", pady=(12, 0))

    def _selected_groups_label(self) -> str:
        selected: list[str] = []
        if self.include_lowercase_var.get():
            selected.append("lower")
        if self.include_uppercase_var.get():
            selected.append("upper")
        if self.include_digits_var.get():
            selected.append("digits")
        if self.include_symbols_var.get():
            selected.append("symbols")
        return ",".join(selected)

    def _toggle_password_visibility(self) -> None:
        show_char = "" if self.show_password_var.get() else "*"
        self.password_entry.configure(show=show_char)

    def _generate(self) -> None:
        try:
            length = int(self.length_var.get())
        except (TypeError, ValueError):
            messagebox.showerror("Invalid length", "Length must be an integer between 8 and 64.")
            return

        try:
            charset_groups = build_charset_from_toggles(
                include_lowercase=self.include_lowercase_var.get(),
                include_uppercase=self.include_uppercase_var.get(),
                include_digits=self.include_digits_var.get(),
                include_symbols=self.include_symbols_var.get(),
            )
            password = generate_password(length, charset_groups)
        except ValueError as exc:
            messagebox.showerror("Invalid settings", str(exc))
            return

        if not validate_password_policy(password, charset_groups):
            messagebox.showerror(
                "Generation error",
                "Password did not satisfy the selected policy. Try generating again.",
            )
            return

        self.password_var.set(password)
        self._toggle_password_visibility()
        self.status_var.set("Password generated.")

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        history_item = f"{timestamp} | len={length} | {self._selected_groups_label()} | {password}"
        self.history_listbox.insert(0, history_item)

        max_history_items = 50
        if self.history_listbox.size() > max_history_items:
            self.history_listbox.delete(max_history_items, tk.END)

    def _copy_password(self) -> None:
        password = self.password_var.get()
        if not password:
            messagebox.showinfo("Nothing to copy", "Generate a password first.")
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(password)
        self.root.update()
        self.status_var.set("Password copied to clipboard.")

    def _clear_history(self) -> None:
        self.history_listbox.delete(0, tk.END)
        self.status_var.set("History cleared.")


def main() -> None:
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
