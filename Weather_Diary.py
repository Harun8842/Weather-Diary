import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime


class WeatherDiary:
    """Класс для управления дневником погоды"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🌤️ Weather Diary")
        self.root.geometry("950x750")
        self.root.minsize(850, 700)
        self.root.configure(bg="#f0f0f0")
        
        self.records = []
        self.filename = "weather_records.json"
        
        # Типы погоды
        self.weather_types = ["Солнечно", "Облачно", "Пасмурно", "Дождь", 
                              "Снег", "Гроза", "Туман", "Ветрено"]
        
        self.create_widgets()
        self.load_records()
    
    def create_widgets(self):
        """Создание элементов интерфейса"""
        
        # Заголовок
        title_label = tk.Label(
            self.root,
            text="🌤️ Weather Diary",
            font=("Arial", 20, "bold"),
            bg="#f0f0f0",
            fg="#1a1a2e"
        )
        title_label.pack(pady=15)
        
        # Фрейм для добавления записи
        add_frame = tk.LabelFrame(
            self.root,
            text="Добавить новую запись",
            font=("Arial", 12, "bold"),
            bg="#ffffff",
            padx=15,
            pady=15
        )
        add_frame.pack(fill="x", padx=20, pady=10)
        
        # Дата
        tk.Label(add_frame, text="Дата (ДД.ММ.ГГГГ):", bg="#ffffff", 
                font=("Arial", 10)).grid(row=0, column=0, sticky="e", pady=5)
        self.entry_date = tk.Entry(add_frame, width=15, font=("Arial", 10))
        self.entry_date.grid(row=0, column=1, padx=10, pady=5)
        self.create_tooltip(self.entry_date, "Введите дату в формате ДД.ММ.ГГГГ")
        
        # Температура
        tk.Label(add_frame, text="Температура (°C):", bg="#ffffff", 
                font=("Arial", 10)).grid(row=0, column=2, sticky="e", pady=5)
        self.entry_temp = tk.Entry(add_frame, width=15, font=("Arial", 10))
        self.entry_temp.grid(row=0, column=3, padx=10, pady=5)
        self.create_tooltip(self.entry_temp, "Введите температуру в градусах Цельсия")
        
        # Описание погоды
        tk.Label(add_frame, text="Описание:", bg="#ffffff", 
                font=("Arial", 10)).grid(row=1, column=0, sticky="e", pady=5)
        self.combo_weather = ttk.Combobox(add_frame, width=20, font=("Arial", 10), 
                                          values=self.weather_types, state="readonly")
        self.combo_weather.grid(row=1, column=1, padx=10, pady=5, sticky="w")
        self.combo_weather.set("Выберите описание")
        self.create_tooltip(self.combo_weather, "Выберите тип погоды")
        
        # Осадки
        tk.Label(add_frame, text="Осадки:", bg="#ffffff", 
                font=("Arial", 10)).grid(row=1, column=2, sticky="e", pady=5)
        self.combo_precipitation = ttk.Combobox(add_frame, width=15, font=("Arial", 10), 
                                                values=["Да", "Нет"], state="readonly")
        self.combo_precipitation.grid(row=1, column=3, padx=10, pady=5, sticky="w")
        self.combo_precipitation.set("Нет")
        self.create_tooltip(self.combo_precipitation, "Выберите наличие осадков")
        
        # Заметки
        tk.Label(add_frame, text="Заметки:", bg="#ffffff", 
                font=("Arial", 10)).grid(row=2, column=0, sticky="e", pady=5)
        self.entry_notes = tk.Entry(add_frame, width=50, font=("Arial", 10))
        self.entry_notes.grid(row=2, column=1, columnspan=3, padx=10, pady=5, sticky="w")
        self.create_tooltip(self.entry_notes, "Необязательно: дополнительные заметки")
        
        # Кнопка добавления
        btn_add = tk.Button(
            add_frame,
            text="➕ Добавить запись",
            command=self.add_record,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 11, "bold"),
            width=20,
            height=2
        )
        btn_add.grid(row=3, column=0, columnspan=4, pady=10)
        self.create_tooltip(btn_add, "Добавить запись о погоде")
        
        # Фрейм для фильтрации и статистики
        filter_frame = tk.LabelFrame(
            self.root,
            text="Фильтрация и статистика",
            font=("Arial", 12, "bold"),
            bg="#ffffff",
            padx=15,
            pady=15
        )
        filter_frame.pack(fill="x", padx=20, pady=10)
        
        # Фильтр по дате
        tk.Label(filter_frame, text="Дата:", bg="#ffffff", 
                font=("Arial", 10)).grid(row=0, column=0, padx=5)
        self.filter_date = tk.Entry(filter_frame, width=12, font=("Arial", 10))
        self.filter_date.grid(row=0, column=1, padx=5)
        self.filter_date.insert(0, "ДД.ММ.ГГГГ")
        self.create_tooltip(self.filter_date, "Фильтр по конкретной дате")
        
        # Фильтр по температуре
        tk.Label(filter_frame, text="Температура выше:", bg="#ffffff", 
                font=("Arial", 10)).grid(row=0, column=2, padx=5)
        self.filter_temp = tk.Entry(filter_frame, width=10, font=("Arial", 10))
        self.filter_temp.grid(row=0, column=3, padx=5)
        self.filter_temp.insert(0, "-50")
        self.create_tooltip(self.filter_temp, "Фильтр по минимальной температуре")
        
        # Кнопки фильтрации
        btn_filter = tk.Button(
            filter_frame,
            text="🔍 Применить",
            command=self.apply_filter,
            bg="#2196F3",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12
        )
        btn_filter.grid(row=0, column=4, padx=10)
        self.create_tooltip(btn_filter, "Применить фильтры")
        
        btn_reset = tk.Button(
            filter_frame,
            text="🔄 Сбросить",
            command=self.reset_filter,
            bg="#FF9800",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12
        )
        btn_reset.grid(row=0, column=5, padx=10)
        self.create_tooltip(btn_reset, "Сбросить все фильтры")
        
        # Статистика
        self.label_stats = tk.Label(
            filter_frame,
            text="🌡️ Средняя температура: 0°C | Записей: 0",
            font=("Arial", 14, "bold"),
            bg="#e3f2fd",
            fg="#1565C0",
            padx=20,
            pady=10
        )
        self.label_stats.grid(row=1, column=0, columnspan=6, pady=15, sticky="ew")
        
        # Таблица записей (Treeview)
        table_frame = tk.Frame(self.root, bg="#ffffff")
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        columns = ("date", "temp", "weather", "precipitation", "notes")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
        
        # Настройка заголовков
        self.tree.heading("date", text="Дата")
        self.tree.heading("temp", text="Температура (°C)")
        self.tree.heading("weather", text="Описание")
        self.tree.heading("precipitation", text="Осадки")
        self.tree.heading("notes", text="Заметки")
        
        # Настройка ширины колонок
        self.tree.column("date", width=100, minwidth=80)
        self.tree.column("temp", width=120, minwidth=80)
        self.tree.column("weather", width=120, minwidth=100)
        self.tree.column("precipitation", width=80, minwidth=60)
        self.tree.column("notes", width=250, minwidth=150)
        
        # Полоса прокрутки
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Кнопки управления
        btn_frame = tk.Frame(self.root, bg="#f0f0f0")
        btn_frame.pack(pady=10)
        
        btn_delete = tk.Button(
            btn_frame,
            text="🗑️ Удалить выбранную",
            command=self.delete_record,
            bg="#f44336",
            fg="white",
            font=("Arial", 10, "bold"),
            width=18,
            height=2
        )
        btn_delete.pack(side="left", padx=5)
        self.create_tooltip(btn_delete, "Удалить выбранную запись")
        
        btn_save = tk.Button(
            btn_frame,
            text="💾 Сохранить",
            command=self.save_records,
            bg="#9C27B0",
            fg="white",
            font=("Arial", 10, "bold"),
            width=18,
            height=2
        )
        btn_save.pack(side="left", padx=5)
        self.create_tooltip(btn_save, "Сохранить данные в JSON")
        
        btn_export = tk.Button(
            btn_frame,
            text="📊 Экспорт отчёта",
            command=self.export_report,
            bg="#00BCD4",
            fg="white",
            font=("Arial", 10, "bold"),
            width=18,
            height=2
        )
        btn_export.pack(side="left", padx=5)
        self.create_tooltip(btn_export, "Экспортировать отчёт в текстовый файл")
        
        # Статус бар
        self.status_label = tk.Label(
            self.root,
            text=f"Всего записей: 0",
            font=("Arial", 10),
            bg="#1a1a2e",
            fg="white",
            pady=5
        )
        self.status_label.pack(fill="x", side="bottom")
    
    def create_tooltip(self, widget, text):
        """Создание подсказки для виджета"""
        tooltip = tk.Toplevel(widget)
        tooltip.wm_overrideredirect(True)
        tooltip.wm_geometry("+0+0")
        tooltip.withdraw()
        
        label = tk.Label(
            tooltip,
            text=text,
            background="#ffffe0",
            relief="solid",
            borderwidth=1,
            font=("Arial", 9)
        )
        label.pack()
        
        def show_tooltip(event):
            tooltip.deiconify()
            x = widget.winfo_rootx() + 20
            y = widget.winfo_rooty() + widget.winfo_height() + 5
            tooltip.wm_geometry(f"+{x}+{y}")
        
        def hide_tooltip(event):
            tooltip.withdraw()
        
        widget.bind("<Enter>", show_tooltip)
        widget.bind("<Leave>", hide_tooltip)
    
    def validate_date(self, date_string):
        """Проверка даты в формате ДД.ММ.ГГГГ"""
        try:
            datetime.strptime(date_string, "%d.%m.%Y")
            return True
        except ValueError:
            messagebox.showerror("Ошибка", "Дата должна быть в формате ДД.ММ.ГГГГ!")
            return False
    
    def validate_temperature(self, temp):
        """Проверка температуры (должна быть числом)"""
        try:
            float(temp)
            return True
        except ValueError:
            messagebox.showerror("Ошибка", "Температура должна быть числом!")
            return False
    
    def validate_weather(self, weather):
        """Проверка описания погоды"""
        if not weather or weather == "Выберите описание":
            messagebox.showerror("Ошибка", "Выберите описание погоды!")
            return False
        return True
    
    def add_record(self):
        """Добавление новой записи о погоде"""
        
        date = self.entry_date.get().strip()
        temp = self.entry_temp.get().strip()
        weather = self.combo_weather.get()
        precipitation = self.combo_precipitation.get()
        notes = self.entry_notes.get().strip()
        
        # Валидация даты
        if not date:
            date = datetime.now().strftime("%d.%m.%Y")
        
        if not self.validate_date(date):
            return
        
        # Валидация температуры
        if not self.validate_temperature(temp):
            return
        
        # Валидация описания
        if not self.validate_weather(weather):
            return
        
        # Создание записи
        record = {
            "date": date,
            "temp": float(temp),
            "weather": weather,
            "precipitation": precipitation,
            "notes": notes if notes else "—"
        }
        
        self.records.append(record)
        self.update_table()
        self.save_records()
        self.calculate_stats()
        
        # Очистка полей
        self.entry_date.delete(0, tk.END)
        self.entry_temp.delete(0, tk.END)
        self.combo_weather.set("Выберите описание")
        self.combo_precipitation.set("Нет")
        self.entry_notes.delete(0, tk.END)
        
        messagebox.showinfo("Успех", f"Запись о погоде за {date} добавлена!")
    
    def delete_record(self):
        """Удаление выбранной записи"""
        
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите запись для удаления!")
            return
        
        index = self.tree.index(selected[0])
        record = self.records[index]
        confirm = messagebox.askyesno("Подтверждение", 
                                      f"Удалить запись за {record['date']}?")
        
        if confirm:
            self.records.pop(index)
            self.update_table()
            self.save_records()
            self.calculate_stats()
            messagebox.showinfo("Успех", "Запись удалена!")
    
    def apply_filter(self):
        """Применение фильтрации"""
        
        date_filter = self.filter_date.get().strip()
        temp_filter = self.filter_temp.get().strip()
        
        # Очистка таблицы
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        filtered = []
        min_temp = -50
        
        # Парсинг фильтра по температуре
        if temp_filter and temp_filter != "-50":
            try:
                min_temp = float(temp_filter)
            except ValueError:
                messagebox.showerror("Ошибка", "Температура должна быть числом!")
                return
        
        # Фильтрация
        for record in self.records:
            # Фильтр по дате
            if date_filter and date_filter != "ДД.ММ.ГГГГ":
                if not self.validate_date(date_filter):
                    return
                if record["date"] != date_filter:
                    continue
            
            # Фильтр по температуре
            if record["temp"] < min_temp:
                continue
            
            filtered.append(record)
        
        # Вывод отфильтрованных
        for record in filtered:
            self.tree.insert("", "end", values=(
                record["date"],
                f"{record['temp']:+.1f}",
                record["weather"],
                record["precipitation"],
                record["notes"]
            ))
        
        # Подсчёт статистики
        if filtered:
            avg_temp = sum(r["temp"] for r in filtered) / len(filtered)
            self.label_stats.config(
                text=f"🌡️ Средняя температура: {avg_temp:.1f}°C | Записей: {len(filtered)}"
            )
        else:
            self.label_stats.config(text="🌡️ Средняя температура: 0°C | Записей: 0")
        
        self.status_label.config(text=f"Показано: {len(filtered)} из {len(self.records)}")
    
    def reset_filter(self):
        """Сброс фильтров"""
        
        self.filter_date.delete(0, tk.END)
        self.filter_date.insert(0, "ДД.ММ.ГГГГ")
        self.filter_temp.delete(0, tk.END)
        self.filter_temp.insert(0, "-50")
        
        self.update_table()
    
    def calculate_stats(self):
        """Подсчёт статистики"""
        
        if self.records:
            avg_temp = sum(r["temp"] for r in self.records) / len(self.records)
            self.label_stats.config(
                text=f"🌡️ Средняя температура: {avg_temp:.1f}°C | Записей: {len(self.records)}"
            )
        else:
            self.label_stats.config(text="🌡️ Средняя температура: 0°C | Записей: 0")
    
    def update_table(self):
        """Обновление таблицы записей"""
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for record in self.records:
            self.tree.insert("", "end", values=(
                record["date"],
                f"{record['temp']:+.1f}",
                record["weather"],
                record["precipitation"],
                record["notes"]
            ))
        
        self.calculate_stats()
        self.status_label.config(text=f"Всего записей: {len(self.records)}")
    
    def save_records(self):
        """Сохранение записей в JSON"""
        
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.records, file, ensure_ascii=False, indent=4)
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить: {e}")
    
    def load_records(self):
        """Загрузка записей из JSON"""
        
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.records = json.load(file)
                self.update_table()
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось загрузить: {e}")
                self.records = []
    
    def export_report(self):
        """Экспорт отчёта в текстовый файл"""
        
        if not self.records:
            messagebox.showwarning("Внимание", "Нет записей для экспорта!")
            return
        
        try:
            with open("weather_report.txt", "w", encoding="utf-8") as file:
                file.write("=" * 70 + "\n")
                file.write("🌤️ WEATHER DIARY — ОТЧЁТ О ПОГОДЕ\n")
                file.write("=" * 70 + "\n\n")
                
                total = len(self.records)
                avg_temp = sum(r["temp"] for r in self.records) / total if total else 0
                max_temp = max(r["temp"] for r in self.records) if self.records else 0
                min_temp = min(r["temp"] for r in self.records) if self.records else 0
                
                # Подсчёт дней с осадками
                precipitation_days = sum(1 for r in self.records if r["precipitation"] == "Да")
                
                file.write(f"Всего записей: {total}\n")
                file.write(f"Средняя температура: {avg_temp:.1f}°C\n")
                file.write(f"Максимальная температура: {max_temp:+.1f}°C\n")
                file.write(f"Минимальная температура: {min_temp:+.1f}°C\n")
                file.write(f"Дней с осадками: {precipitation_days}\n\n")
                file.write("-" * 70 + "\n\n")
                
                # Группировка по типам погоды
                weather_types = {}
                for record in self.records:
                    w_type = record["weather"]
                    if w_type not in weather_types:
                        weather_types[w_type] = 0
                    weather_types[w_type] += 1
                
                file.write("📊 ПО ТИПАМ ПОГОДЫ:\n\n")
                for w_type, count in sorted(weather_types.items(), key=lambda x: x[1], reverse=True):
                    file.write(f"  {w_type}: {count} дней\n")
                
                file.write("\n" + "-" * 70 + "\n\n")
                file.write("📋 ВСЕ ЗАПИСИ:\n\n")
                
                for record in self.records:
                    file.write(f"  📅 {record['date']} | {record['temp']:+.1f}°C | "
                              f"{record['weather']:12} | Осадки: {record['precipitation']}\n")
                    if record["notes"] != "—":
                        file.write(f"     Заметки: {record['notes']}\n")
                    file.write("\n")
                
                file.write("=" * 70 + "\n")
            
            messagebox.showinfo("Успех", "Отчёт экспортирован в weather_report.txt!")
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось экспортировать: {e}")


# Запуск приложения
if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherDiary(root)
    root.mainloop()
