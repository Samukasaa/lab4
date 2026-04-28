#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Оконный интерфейс приложения."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from model.data_model import DataModel
from command.command_processor import CommandProcessor
from parser.object_parser import ObjectParser, ParsingError, ValidationError


class AppView:
    """Оконный интерфейс. Отвечает только за отображение и взаимодействие."""

    def __init__(self, model: DataModel, processor: CommandProcessor):
        self.model = model
        self.processor = processor
        self.root = tk.Tk()
        self.root.title("Управление объектами (Практическая 4)")
        self.root.geometry("850x450")
        self._build_ui()

    def _build_ui(self) -> None:
        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill=tk.X, padx=5, pady=5)

        ttk.Button(toolbar, text="Загрузить данные", command=self.load_data).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Выполнить команды", command=self.run_commands).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Добавить объект", command=self.add_object_dialog).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Удалить выделенный", command=self.delete_selected).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Сохранить в файл", command=self.save_data).pack(side=tk.LEFT, padx=2)

        self.tree = ttk.Treeview(self.root, columns=("name", "price", "cook_time", "quality"), show="headings")
        self.tree.heading("name", text="Название")
        self.tree.heading("price", text="Цена")
        self.tree.heading("cook_time", text="Время приготовления")
        self.tree.heading("quality", text="Качество")
        self.tree.column("name", width=250)
        self.tree.column("price", width=150, anchor=tk.CENTER)
        self.tree.column("cook_time", width=150, anchor=tk.CENTER)
        self.tree.column("quality", width=150, anchor=tk.CENTER)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.refresh_table()

    def refresh_table(self) -> None:
        for item in self.tree.get_children():
            self.tree.delete(item)
        for obj in self.model.objects:
            self.tree.insert("", tk.END, values=obj.to_tuple())

    def load_data(self) -> None:
        path = filedialog.askopenfilename(filetypes=[("Текстовые файлы", "*.txt")])
        if path:
            self.model.load_from_file(path)
            self.refresh_table()

    def run_commands(self) -> None:
        path = filedialog.askopenfilename(filetypes=[("Файлы команд", "*.cmd *.txt")])
        if path:
            self.processor.process_file(path)
            self.refresh_table()

    def add_object_dialog(self) -> None:
        win = tk.Toplevel(self.root)
        win.title("Новый объект")
        win.geometry("350x220")

        ttk.Label(win, text="Название:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        e_name = ttk.Entry(win, width=30)
        e_name.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(win, text="Цена:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        e_price = ttk.Entry(win, width=30)
        e_price.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(win, text="Время (ЧЧ:ММ):").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        e_time = ttk.Entry(win, width=30)
        e_time.grid(row=2, column=1, padx=5, pady=5)

        ttk.Label(win, text="Качество:").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        e_quality = ttk.Entry(win, width=30)
        e_quality.grid(row=3, column=1, padx=5, pady=5)
        e_quality.insert(0, "normal")

        def confirm():
            raw = f'{e_name.get()} {e_price.get()} {e_time.get()} {e_quality.get()}'
            try:
                self.model.add(ObjectParser.parse(raw))
                self.refresh_table()
                win.destroy()
            except (ParsingError, ValidationError) as e:
                messagebox.showerror("Ошибка ввода", str(e))

        ttk.Button(win, text="Добавить", command=confirm).grid(row=4, column=0, columnspan=2, pady=10)

    def delete_selected(self) -> None:
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите объект в таблице")
            return
        idx = self.tree.index(selected[0])
        try:
            self.model.remove_by_index(idx)
            self.refresh_table()
        except IndexError as e:
            messagebox.showerror("Ошибка", str(e))

    def save_data(self) -> None:
        path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Текстовые файлы", "*.txt")])
        if path:
            self.model.save_to_file(path)
            messagebox.showinfo("Успех", "Данные успешно сохранены")

    def run(self) -> None:
        self.root.mainloop()