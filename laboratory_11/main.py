import tkinter as tk
from tkinter import messagebox, ttk

STATUS_RESET_DELAY_MS = 2500
ELECTIVES = [
    "История искусств",
    "Прикладная психология",
    "Введение в нейронауки",
]


def create_app() -> tuple[tk.Tk, dict[str, tk.StringVar], ttk.Entry, tk.Listbox, list[tuple[str, str]]]:
    root = tk.Tk()
    root.title("Запись на факультатив — Вариант 1")
    root.geometry("640x440")

    full_name_var = tk.StringVar()
    elective_var = tk.StringVar(value=ELECTIVES[0])
    status_var = tk.StringVar(value="Готово")
    count_var = tk.StringVar(value="Записей: 0")
    enrollments: list[tuple[str, str]] = []

    after_id: str | None = None

    def reset_status() -> None:
        nonlocal after_id
        after_id = None
        status_var.set("Готово")

    def set_status(text: str) -> None:
        nonlocal after_id
        if after_id is not None:
            root.after_cancel(after_id)
        status_var.set(text)
        after_id = root.after(STATUS_RESET_DELAY_MS, reset_status)

    def refresh_counter() -> None:
        count_var.set(f"Записей: {len(enrollments)}")

    def enroll() -> None:
        full_name = full_name_var.get().strip()
        elective = elective_var.get()

        if len(full_name) < 2:
            messagebox.showwarning("Проверка", "Введите ФИО студента")
            name_entry.focus_set()
            return

        item = (full_name, elective)
        if item in enrollments:
            set_status("Такая запись уже существует")
            return

        enrollments.append(item)
        result_list.insert(tk.END, f"{full_name} — {elective}")
        refresh_counter()
        set_status("Запись добавлена")
        full_name_var.set("")
        name_entry.focus_set()

    def enroll_from_event(_event: tk.Event) -> None:
        enroll()

    def delete_selected_enrollment() -> None:
        selection = result_list.curselection()
        if not selection:
            set_status("Выберите запись в списке")
            return

        index = selection[0]
        removed = enrollments.pop(index)
        result_list.delete(index)
        refresh_counter()

        if enrollments:
            next_index = min(index, len(enrollments) - 1)
            result_list.selection_set(next_index)
            result_list.activate(next_index)

        set_status(f"Удалена запись: {removed[0]}")

    def delete_selected_from_event(_event: tk.Event) -> str:
        delete_selected_enrollment()
        return "break"

    def clear_all() -> None:
        if not enrollments:
            set_status("Список уже пуст")
            return

        if not messagebox.askyesno("Подтверждение", "Удалить все записи на факультативы?"):
            return

        enrollments.clear()
        result_list.delete(0, tk.END)
        refresh_counter()
        set_status("Список очищен")

    frame = ttk.Frame(root, padding=16)
    frame.pack(fill="both", expand=True)
    frame.columnconfigure(1, weight=1)
    frame.rowconfigure(3, weight=1)

    ttk.Label(frame, text="ФИО").grid(row=0, column=0, sticky="w", pady=5)
    name_entry = ttk.Entry(frame, textvariable=full_name_var)
    name_entry.grid(row=0, column=1, columnspan=2, sticky="ew", padx=8, pady=5)

    ttk.Label(frame, text="Факультатив").grid(row=1, column=0, sticky="w", pady=5)
    elective_box = ttk.Combobox(
        frame,
        textvariable=elective_var,
        state="readonly",
        values=ELECTIVES,
    )
    elective_box.grid(row=1, column=1, columnspan=2, sticky="ew", padx=8, pady=5)

    enroll_button = ttk.Button(frame, text="Записать", command=enroll)
    enroll_button.grid(row=2, column=1, sticky="ew", padx=8, pady=8)

    clear_button = ttk.Button(frame, text="Очистить список", command=clear_all)
    clear_button.grid(row=2, column=2, sticky="ew", pady=8)

    result_list = tk.Listbox(frame, height=10, exportselection=False)
    result_list.grid(row=3, column=0, columnspan=3, sticky="nsew", pady=8)

    ttk.Label(frame, textvariable=count_var).grid(row=4, column=0, sticky="w")
    ttk.Label(frame, textvariable=status_var).grid(row=4, column=1, columnspan=2, sticky="e")

    root.bind("<Return>", enroll_from_event)
    root.bind("<Delete>", delete_selected_from_event)
    result_list.bind("<Delete>", delete_selected_from_event)
    name_entry.focus_set()

    vars_map = {
        "full_name": full_name_var,
        "elective": elective_var,
        "status": status_var,
        "count": count_var,
    }
    return root, vars_map, name_entry, result_list, enrollments


if _name_ == "_main_":
    app_root, _, _, _, _ = create_app()
    app_root.mainloop()
