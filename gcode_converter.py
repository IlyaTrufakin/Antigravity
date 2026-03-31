import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import re
import os

class GCodeConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("G-Code: Поворотная Головка V2")
        self.root.geometry("500x480")
        self.root.resizable(False, False)
        
        self.setup_ui()
        
    def setup_ui(self):
        style = ttk.Style()
        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("TButton", font=("Segoe UI", 10))
        style.configure("TRadiobutton", font=("Segoe UI", 10))
        
        # Блок выбора файла
        frame_file = ttk.LabelFrame(self.root, text="Выбор файла", padding=(10, 5))
        frame_file.pack(fill=tk.X, padx=10, pady=10)
        
        self.filepath_var = tk.StringVar()
        lbl_filepath = ttk.Label(frame_file, textvariable=self.filepath_var, foreground="gray")
        lbl_filepath.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.filepath_var.set("Файл не выбран...")
        
        btn_browse = ttk.Button(frame_file, text="Обзор...", command=self.browse_file)
        btn_browse.pack(side=tk.RIGHT)
        
        # Выбор направления фрезы
        frame_dir = ttk.LabelFrame(self.root, text="Направление инструмента (куда смотрит фреза?)", padding=(10, 5))
        frame_dir.pack(fill=tk.X, padx=10, pady=5)
        
        self.dir_var = tk.StringVar(value="+X")
        ttk.Radiobutton(frame_dir, text="Инструмент вправо (+X) (Ось: X=-Z, Y=Y, Z=X. G19. Дуги инверт.)", variable=self.dir_var, value="+X").pack(anchor=tk.W, pady=2)
        ttk.Radiobutton(frame_dir, text="Инструмент влево (-X)   (Ось: X=Z, Y=Y, Z=-X. G19. Дуги норм.)", variable=self.dir_var, value="-X").pack(anchor=tk.W, pady=2)
        ttk.Radiobutton(frame_dir, text="Инструмент от себя (+Y) (Ось: X=X, Y=-Z, Z=Y. G18. Дуги норм.)", variable=self.dir_var, value="+Y").pack(anchor=tk.W, pady=2)
        ttk.Radiobutton(frame_dir, text="Инструмент на себя (-Y) (Ось: X=X, Y=Z, Z=-Y. G18. Дуги инверт.)", variable=self.dir_var, value="-Y").pack(anchor=tk.W, pady=2)
        
        # Настройки G43 / G44
        frame_g43 = ttk.LabelFrame(self.root, text="Обработка корректоров длины (G43 / G44)", padding=(10, 5))
        frame_g43.pack(fill=tk.X, padx=10, pady=5)
        
        self.g43_var = tk.StringVar(value="change_axis")
        ttk.Radiobutton(frame_g43, text="1. Заменить ось как везде (напр. G43 X-50. H1)", variable=self.g43_var, value="change_axis").pack(anchor=tk.W, pady=2)
        ttk.Radiobutton(frame_g43, text="2. Удалить координату (сохранить H) (напр. G43 H1)", variable=self.g43_var, value="remove_coord").pack(anchor=tk.W, pady=2)
        ttk.Radiobutton(frame_g43, text="3. Оставить Z как в оригинале (напр. G43 Z50. H1)", variable=self.g43_var, value="keep_z").pack(anchor=tk.W, pady=2)
        ttk.Radiobutton(frame_g43, text="4. Закомментировать всю строку G43/G44", variable=self.g43_var, value="comment_out").pack(anchor=tk.W, pady=2)
        
        # Кнопка Конвертировать
        btn_convert = ttk.Button(self.root, text="Конвертировать и Сохранить", command=self.convert_file)
        btn_convert.pack(pady=15, ipadx=10, ipady=5)
        
    def browse_file(self):
        filename = filedialog.askopenfilename(
            title="Выберите G-Code файл",
            filetypes=(("G-Code/Текст", "*.txt;*.nc;*.gcode;*.tap"), ("Все файлы", "*.*"))
        )
        if filename:
            self.filepath_var.set(filename)
            
    def format_val(self, val_str, sign_multiplier):
        try:
            val = float(val_str)
        except ValueError:
            return val_str
            
        if sign_multiplier == -1:
            if val_str.startswith('-'): return val_str[1:]
            elif val_str.startswith('+'): return '-' + val_str[1:]
            else: return '-' + val_str
        return val_str

    def convert_file(self):
        filepath = self.filepath_var.get()
        if not filepath or filepath == "Файл не выбран...":
            messagebox.showwarning("Внимание", "Пожалуйста, выберите файл G-кода.")
            return
            
        if not os.path.exists(filepath):
            messagebox.showerror("Ошибка", f"Файл не найден:\n{filepath}")
            return
            
        direction = self.dir_var.get()
        g43_mode = self.g43_var.get()
        
        pattern = re.compile(r'([A-Za-z])(\s*)([-+]?(?:\d+\.?\d*|\.\d+))')
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                lines = f.readlines()
        except UnicodeDecodeError:
            try:
                with open(filepath, 'r', encoding='cp1251') as f:
                    lines = f.readlines()
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось прочитать файл:\n{e}")
                return

        converted_lines = []
        for line in lines:
            line = line.rstrip('\n')
            
            comment = ""
            code = line
            
            if '(' in line:
                idx = line.find('(')
                code = line[:idx]
                comment = line[idx:]
            elif ';' in line:
                idx = line.find(';')
                code = line[:idx]
                comment = line[idx:]
                
            # Персональная обработка строк G43 / G44
            if 'G43' in code or 'G44' in code:
                if g43_mode == "comment_out":
                    converted_lines.append("(" + line + ") (Коррекция закомментирована по выбору пользователя)")
                    continue
                elif g43_mode == "remove_coord":
                    # Удаляем все слова X/Y/Z из строки с G43
                    code = re.sub(r'[XYZ]\s*[-+]?(?:\d+\.?\d*|\.\d+)', '', code)
            
            def process_word(m):
                letter = m.group(1).upper()
                space = m.group(2)
                val_str = m.group(3)
                try: 
                    val = float(val_str)
                except: 
                    return m.group(0)
                
                # Защита слова Z для "Оставить Z" в G43
                if g43_mode == "keep_z" and ('G43' in code or 'G44' in code) and letter == 'Z':
                    return m.group(0)

                # Замена X и Z
                if direction == "+X": 
                    if letter == 'X': return 'Z' + space + val_str
                    if letter == 'Z': return 'X' + space + self.format_val(val_str, -1)
                    if letter == 'I': return 'K' + space + val_str
                    if letter == 'K': return 'I' + space + self.format_val(val_str, -1)
                    if letter == 'G':
                        if val in (2, 2.0): return 'G' + space + val_str.replace('2', '3')
                        if val in (3, 3.0): return 'G' + space + val_str.replace('3', '2')
                        if val in (41, 41.0): return 'G' + space + val_str.replace('41', '42')
                        if val in (42, 42.0): return 'G' + space + val_str.replace('42', '41')
                        if val in (17, 17.0): return 'G' + space + val_str.replace('17', '19')
                        if val in (19, 19.0): return 'G' + space + val_str.replace('19', '17')
                        
                elif direction == "-X": 
                    if letter == 'X': return 'Z' + space + self.format_val(val_str, -1)
                    if letter == 'Z': return 'X' + space + val_str
                    if letter == 'I': return 'K' + space + self.format_val(val_str, -1)
                    if letter == 'K': return 'I' + space + val_str
                    if letter == 'G':
                        if val in (17, 17.0): return 'G' + space + val_str.replace('17', '19')
                        if val in (19, 19.0): return 'G' + space + val_str.replace('19', '17')
                        
                # Замена Y и Z
                elif direction == "+Y": 
                    if letter == 'Y': return 'Z' + space + val_str
                    if letter == 'Z': return 'Y' + space + self.format_val(val_str, -1)
                    if letter == 'J': return 'K' + space + val_str
                    if letter == 'K': return 'J' + space + self.format_val(val_str, -1)
                    if letter == 'G':
                        if val in (17, 17.0): return 'G' + space + val_str.replace('17', '18')
                        if val in (18, 18.0): return 'G' + space + val_str.replace('18', '17')
                        
                elif direction == "-Y": 
                    if letter == 'Y': return 'Z' + space + self.format_val(val_str, -1)
                    if letter == 'Z': return 'Y' + space + val_str
                    if letter == 'J': return 'K' + space + self.format_val(val_str, -1)
                    if letter == 'K': return 'J' + space + val_str
                    if letter == 'G':
                        if val in (2, 2.0): return 'G' + space + val_str.replace('2', '3')
                        if val in (3, 3.0): return 'G' + space + val_str.replace('3', '2')
                        if val in (41, 41.0): return 'G' + space + val_str.replace('41', '42')
                        if val in (42, 42.0): return 'G' + space + val_str.replace('42', '41')
                        if val in (17, 17.0): return 'G' + space + val_str.replace('17', '18')
                        if val in (18, 18.0): return 'G' + space + val_str.replace('18', '17')

                return m.group(0)

            new_code = pattern.sub(process_word, code)
            converted_lines.append(new_code + comment)
            
        name, ext = os.path.splitext(os.path.basename(filepath))
        d_str = direction.replace('+', 'Plus_').replace('-', 'Minus_')
        save_path = filedialog.asksaveasfilename(
            initialdir=os.path.dirname(filepath),
            initialfile=f"{name}_{d_str}{ext}",
            title="Сохранить файл",
            defaultextension=".txt",
            filetypes=(("Текстовые файлы", "*.txt;*.nc"), ("Все файлы", "*.*"))
        )
        
        if save_path:
            try:
                with open(save_path, 'w', encoding='utf-8') as f:
                    for line in converted_lines:
                        f.write(line + '\n')
                messagebox.showinfo("Успех", f"Файл сохранён:\n{save_path}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось сохранить файл:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = GCodeConverter(root)
    root.mainloop()
