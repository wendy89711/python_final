# python_final

- [繁體中文版](README_zh.md)
- A desktop app built with Qt for Python (PyQt / PySide), featuring a main window, a map window, and a maze generator. **Its purpose is to help learners with no coding background grasp introductory programming concepts through gameplay.**

## Demo

![Project Demo](demo_image/UI_main.png)
![Project Demo](demo_image/UI_map.png)
![Project Demo](demo_image/UI_hint.png)

## How to run

1. Launch the app `main.py` to open the **MainWindow**.  
2. Open the **MapWindow** as needed to load or generate maps/mazes.  
3. Operate via custom widgets (see `WidgetComponents.py`) and tweak parameters.  
4. Call into `Maze_make.py` to generate mazes or path data as needed.  



## Project Structure

```
python_final/
├─ font/                   # Font assets
├─ hint file/              # Hints / instructional materials for user
├─ pic/                    # Image assets (icons, illustrations, etc.)
├─ ScriptParser/           # Script/config parsing
├─ ui file/                # Qt Designer .ui files
├─ use for test/           # Test data
├─ script/
│   ├─ main.py                 # Entry point
│   ├─ MainWindow.py           # Main window logic
│   ├─ MainWindowUI.py         # Main window UI (generated from .ui)
│   ├─ MapWindow.py            # Map window logic
│   ├─ MapWindowUI.py          # Map window UI (generated from .ui)
│   ├─ Maze_make.py            # Maze generation helpers/classes
│   ├─ WidgetComponents.py     # Shared/custom widgets & utilities
├─ References.txt          # References/links
└─ README.md
```



## Dev Notes: Convert `.ui` to `*UI.py`

If modify Qt Designer `.ui` files under `ui file/`, regenerate the Python UI classes:

```bash
# Example for PyQt5 (pyuic5 is installed alongside the package)
pyuic5 -x "ui file/MainWindow.ui" -o MainWindowUI.py
pyuic5 -x "ui file/MapWindow.ui"   -o MapWindowUI.py
```

### Example
```python
# Example with PyQt5. If use PySide6, switch to: from PySide6 import QtWidgets, etc.
from PyQt5 import QtWidgets
from MainWindowUI import Ui_MainWindow  # Class generated from the .ui file

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)  # Initialize UI elements
        # TODO: Bind events and add custom logic
        # e.g., self.ui.generateButton.clicked.connect(self.on_generate_clicked)

def main():
    app = QtWidgets.QApplication([])
    w = MainWindow()
    w.show()
    app.exec_()  # Enter event loop

if __name__ == "__main__":
    main()
```
