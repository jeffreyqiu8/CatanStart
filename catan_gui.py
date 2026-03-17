"""Catan Start Generator – Tkinter GUI."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk, messagebox

from catan_start_generator import (
    AUGMENT_POOL,
    validate_inputs,
    generate_augment_offers,
    generate_order,
)


class CatanApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Catan Start Generator")
        self.minsize(520, 400)
        self.configure(padx=16, pady=16)

        # --- Controls ---
        ctrl = ttk.Frame(self)
        ctrl.pack(fill="x")

        ttk.Label(ctrl, text="Number of players:").pack(side="left")
        self.player_var = tk.IntVar(value=3)
        for n in (3, 4):
            ttk.Radiobutton(ctrl, text=str(n), variable=self.player_var, value=n).pack(side="left", padx=4)

        ttk.Button(ctrl, text="Generate", command=self._generate).pack(side="left", padx=(16, 0))

        # --- Results area ---
        self.result_text = tk.Text(self, wrap="word", state="disabled", font=("Consolas", 10))
        self.result_text.pack(fill="both", expand=True, pady=(12, 0))

        scrollbar = ttk.Scrollbar(self, command=self.result_text.yview)
        self.result_text.configure(yscrollcommand=scrollbar.set)

    def _generate(self) -> None:
        player_count = self.player_var.get()

        try:
            validate_inputs(player_count, AUGMENT_POOL)
        except ValueError as exc:
            messagebox.showerror("Invalid input", str(exc))
            return

        offers = generate_augment_offers(player_count, AUGMENT_POOL)
        settlement_order = generate_order(player_count)
        roll_order = generate_order(player_count)

        lines: list[str] = []
        lines.append("=== Augment Offers ===\n")
        for i, offer in enumerate(offers, 1):
            lines.append(f"Player {i}:")
            for aug in offer:
                lines.append(f"  - {aug.name}: {aug.description}")
            lines.append("")

        lines.append("=== Settlement Order ===")
        for pos, player in enumerate(settlement_order, 1):
            lines.append(f"  {pos}. Player {player}")

        lines.append("\n=== Roll Order ===")
        for pos, player in enumerate(roll_order, 1):
            lines.append(f"  {pos}. Player {player}")

        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", "end")
        self.result_text.insert("1.0", "\n".join(lines))
        self.result_text.configure(state="disabled")


if __name__ == "__main__":
    app = CatanApp()
    app.mainloop()
