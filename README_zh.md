# python_final

- [English Version](README.md)
- 一個使用 Qt for Python（PyQt / PySide）開發的桌面應用程式，包含主視窗、地圖視窗以及迷宮生成器。**目的在於幫助沒有程式基礎的學習者，透過遊戲過程理解基礎的程式設計概念。**

## 範例展示

![專案範例](demo_image/UI_main.png)  
![專案範例](demo_image/UI_map.png)  
![專案範例](demo_image/UI_hint.png)  

## 執行方式

1. 執行 `main.py` 以開啟 **MainWindow**。  
2. 視需要開啟 **MapWindow**，用來載入或生成地圖/迷宮。  
3. 透過自訂元件操作（參見 `WidgetComponents.py`），並可調整參數。  
4. 呼叫 `Maze_make.py` 以生成迷宮或路徑資料。  

## 專案結構
```bash
python_final/
├─ font/ # 字型資源
├─ hint file/ # 使用者提示 / 教學說明
├─ pic/ # 圖像資源（圖示、插圖等）
├─ ScriptParser/ # 腳本/配置解析
├─ ui file/ # Qt Designer .ui 檔案
├─ use for test/ # 測試用資料
├─ script/
│ ├─ main.py # 入口程式
│ ├─ MainWindow.py # 主視窗邏輯
│ ├─ MainWindowUI.py # 主視窗 UI（由 .ui 轉換生成）
│ ├─ MapWindow.py # 地圖視窗邏輯
│ ├─ MapWindowUI.py # 地圖視窗 UI（由 .ui 轉換生成）
│ ├─ Maze_make.py # 迷宮生成輔助程式/類別
│ ├─ WidgetComponents.py # 共用/自訂元件與工具
├─ References.txt # 參考資料 / 連結
└─ README.md
```


## Notes：將 `.ui` 轉換成 `*UI.py`

若修改了 `ui file/` 下的 Qt Designer `.ui` 檔案，需要重新生成對應的 Python UI 類別：

```bash
# PyQt5 範例（pyuic5 與套件一併安裝）
pyuic5 -x "ui file/MainWindow.ui" -o MainWindowUI.py
pyuic5 -x "ui file/MapWindow.ui"   -o MapWindowUI.py
```

```bash
# 以下以 PyQt5 為例，若使用 PySide6，請改為：from PySide6 import QtWidgets, etc.
from PyQt5 import QtWidgets
from MainWindowUI import Ui_MainWindow  # 從 .ui 檔案生成的類別

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)  # 初始化 UI 元件
        # TODO: 綁定事件並加入自訂邏輯
        # 例如：self.ui.generateButton.clicked.connect(self.on_generate_clicked)

def main():
    app = QtWidgets.QApplication([])
    w = MainWindow()
    w.show()
    app.exec_()  # 進入事件迴圈

if __name__ == "__main__":
    main()

```
