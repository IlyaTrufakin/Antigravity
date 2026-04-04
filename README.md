# G-Code Right Angle Head Converter

[Русская версия ниже](#g-code-конвертер-для-поворотной-головки)

A Python-based utility with a graphical user interface (GUI) designed to automatically convert standard CNC G-code for use with right-angle milling heads. It modifies toolpaths, drill cycles, and plane selections based on the physical orientation of the right-angle head.

## Features

- **Axes Swapping:** Automatically replaces X/Z or Y/Z coordinates depending on the spindle orientation (+X, -X, +Y, -Y).
- **Arc Adjustments:** Modifies `I`, `J`, `K` parameters and converts `G02`/`G03` arc directions to match the new planes.
- **Drill Cycle Conversion:** Converts standard `G83` Z-axis pecking cycles into `G84`, `G85`, `G86`, or `G87` cycles depending on the working axis.
- **Plane Selection (`G18`/`G19`):** Automatically injects the correct plane selection command before the program initialization header.
- **Spindle Direction:** Always safely swaps `M03` (Clockwise) to `M04` (Counter-Clockwise) suitable for the right angle transmission.
- **Tool Radius Compensation:** Auto-adjusts `G41` and `G42` according to the selected view plane.
- **Macro & Toolchange Cleaning:** Removes unnecessary origin returns (e.g., inside `G49`), tool change macros (`L06`, `T#50`, etc.), and trailing zero returns.
- **Tool Length Compensation (`G43`):** Supports conditional conversion of tool length compensations.

## Requirements

- Python 3.x
- `tkinter` (usually comes pre-installed with Python)

## How to use

1. Run the `gcode_converter.py` script or the compiled executable.
2. Click **Browse...** to select your source G-code file (`.tap`, `.nc`, `.txt`, `.gcode`).
3. Select the physical direction your right angle head tool is facing (+X, -X, +Y, -Y).
4. Click **Convert and Save**. The script will prompt you to save the new converted file.

## Build to Executable

To compile the application into a standalone `.exe` for Windows, run:
```bash
python -m pip install pyinstaller
python -m PyInstaller --noconfirm --onefile --windowed --name "GCode_Right_Angle_Converter" "gcode_converter.py"
```
Or simply use the included `build.bat` script.

---

# G-Code Конвертер для Поворотной Головки

Утилита на Python с графическим интерфейсом (GUI), предназначенная для автоматической конвертации стандартного G-кода для работы с угловыми (поворотными) фрезерными головками на ЧПУ станках. Программа пересчитывает траектории, циклы сверления и плоскости обработки в зависимости от физической ориентации инструмента.

## Основные возможности

- **Замена осей:** Автоматическая подмена координат X/Z или Y/Z в зависимости от того, куда направлен инструмент (+X, -X, +Y, -Y).
- **Корректировка дуг:** Замена параметров центров дуг `I`, `J`, `K` и инверсия направлений круговой интерполяции `G02`/`G03` с учетом выбранной плоскости.
- **Замена циклов сверления:** Конвертация стандартного цикла глубокого сверления по оси Z (`G83`) в циклы `G84`, `G85`, `G86` или `G87` по соответствующим осям.
- **Выбор плоскости (`G18`/`G19`):** Автоматическая вставка команды выбора правильной рабочей плоскости в начало программы, перед строками инициализации.
- **Вращение шпинделя:** Принудительная замена команды `M03` на `M04` под кинематику угловой головки.
- **Коррекция на радиус:** Адаптация `G41` и `G42` для правильной работы в новых осях.
- **Очистка макросов и смен инструмента:** Удаление лишних макрокоманд автосмены (`L06`, `T#50`), небезопасных отводов в `Z0` (в строках `G49`) и финальных возвратов в ноль детали.
- **Коррекция на длину (`G43`):** Вариативная логика обработки длины инструмента.

## Требования

- Python 3.x
- `tkinter` (как правило, поставляется вместе с установщиком Python)

## Как использовать

1. Запустите скрипт `gcode_converter.py` или уже скомпилированный `.exe` файл (из папки `dist`).
2. Нажмите **Обзор...** и выберите исходный файл G-кода (`.tap`, `.nc`, `.txt`, `.gcode`).
3. Укажите направление инструмента угловой головки (вправо +X, влево -X, от себя +Y, на себя -Y).
4. Нажмите **Конвертировать и Сохранить**. Затем выберите, куда сохранить готовый файл.

## Сборка в EXE

Чтобы собрать программу в независимый `.exe` файл для Windows, выполните:
```bash
python -m pip install pyinstaller
python -m PyInstaller --noconfirm --onefile --windowed --name "GCode_Right_Angle_Converter" "gcode_converter.py"
```
Или просто запустите приложенный скрипт `build.bat`.
