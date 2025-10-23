#!/usr/bin/env python3
"""
SYSTÈME GPR - DÉTECTEUR DE CAVITÉS
Design Cyberpunk Sci-Fi
AVEC CONSOLE DEBUG HARDWARE (F12 pour afficher/masquer)
"""

import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QFontDatabase, QKeySequence
from ui.main_window import MainWindow
from debug_console import DebugConsole

class GPRApplication(QApplication):
    """Application GPR avec console debug intégrée"""
    
    def __init__(self, argv):
        super().__init__(argv)
        
        # Configuration
        self.setAttribute(Qt.AA_EnableHighDpiScaling, True)
        self.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
        
        # Police
        QFontDatabase.addApplicationFont("fonts/Orbitron.ttf")
        self.setFont(QFont("Arial", 10))
        
        # Fenêtre principale
        self.main_window = MainWindow()
        
        # ⭐ CONSOLE DEBUG (cachée au départ)
        self.debug_console = DebugConsole()
        
        # ⭐ ÉCRAN 7 POUCES (800x480) pour la fenêtre principale
        self.main_window.setFixedSize(800, 480)
        self.main_window.setWindowTitle("GPR SYSTEM - 7 POUCES")
        
        # Positionner fenêtres côte à côte
        screen = self.primaryScreen().geometry()
        
        # Fenêtre principale à gauche
        self.main_window.move(50, 100)
        
        # Console debug à droite
        self.debug_console.move(870, 100)
        
        # Installer filtre événements pour F12
        self.installEventFilter(self)
        
        self.main_window.show()
        # Console cachée au départ (appuyer F12 pour afficher)
    
    def eventFilter(self, obj, event):
        """Filtre pour capturer F12"""
        if event.type() == event.KeyPress:
            if event.key() == Qt.Key_F12:
                # Toggle console debug
                if self.debug_console.isVisible():
                    self.debug_console.hide()
                else:
                    self.debug_console.show()
                    self.debug_console.raise_()
                return True
        return super().eventFilter(obj, event)

def main():
    """Lance l'application GPR avec debug"""
    app = GPRApplication(sys.argv)
    
    print("\n" + "="*60)
    print("🚀 GPR SYSTEM - Mode Debug Activé")
    print("="*60)
    print("📱 Fenêtre principale : 800x480 (écran 7 pouces)")
    print("🔧 Console debug : Appuyez F12 pour afficher/masquer")
    print("="*60 + "\n")
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()