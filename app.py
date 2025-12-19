import sys
from PySide6 import QtWidgets
from components.ui.SplashScreen import SplashScreen
from components.ui.MainWindow import MainWindow

class AppController:
    def __init__(self):
        self.splash = SplashScreen()
        self.splash.finished.connect(self.show_main_window)
        self.splash.show()

    def show_main_window(self):
        self.main = MainWindow()
        self.main.show() 

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    
    controller = AppController()
    
    sys.exit(app.exec())