"""
Fenêtre principale GPR - Design Cyberpunk
Gère navigation entre pages et persistance paramètres
"""

from PyQt5.QtWidgets import QMainWindow, QStackedWidget, QMessageBox
from PyQt5.QtCore import Qt
from ui.pages.page_menu import PageMenu
from ui.pages.page_options import PageOptions
from ui.pages.page_scan_static import PageScanStatic
from ui.pages.page_scan_detecteur import PageScanDetecteur
from ui.pages.page_scan_2d import PageScan2D
from ui.pages.page_scan_3d import PageScan3D
from ui.pages.page_scan_3d_visualisation import PageScan3DVisualisation
from ui.pages.page_historique import PageHistorique
from ui.styles import MAIN_WINDOW_STYLE
import config

class MainWindow(QMainWindow):
    """Fenêtre principale avec navigation Cyberpunk"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GPR SYSTEM v1.0 - CYBERPUNK")
        
        # Plein écran sans barre titre
        self.setWindowState(Qt.WindowFullScreen)
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setMinimumSize(800, 480)
        
        # Style Cyberpunk
        self.setStyleSheet(MAIN_WINDOW_STYLE)
        
        # Stack widget pour navigation
        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)
        
        # Créer toutes les pages
        self.page_menu = PageMenu(self)
        self.page_options = PageOptions(self)
        self.page_scan_static = PageScanStatic(self)
        self.page_scan_detecteur = PageScanDetecteur(self)
        self.page_scan_2d = PageScan2D(self)
        self.page_scan_3d = PageScan3D(self)
        self.page_scan_3d_viz = PageScan3DVisualisation(self)
        self.page_historique = PageHistorique(self)
        
        # Ajouter au stack (indices)
        self.stack.addWidget(self.page_menu)           # 0
        self.stack.addWidget(self.page_options)        # 1
        self.stack.addWidget(self.page_scan_static)    # 2
        self.stack.addWidget(self.page_scan_detecteur) # 3
        self.stack.addWidget(self.page_scan_2d)        # 4
        self.stack.addWidget(self.page_scan_3d)        # 5
        self.stack.addWidget(self.page_scan_3d_viz)    # 6
        self.stack.addWidget(self.page_historique)     # 7
        
        # Afficher menu principal
        self.show_menu()
    
    def show_menu(self):
        """Retour menu principal"""
        self.stack.setCurrentIndex(0)
    
    def show_options(self):
        """Affiche options"""
        self.stack.setCurrentIndex(1)
    
    def show_scan(self):
        """Affiche scan selon type sélectionné"""
        scan_type = config.SCAN_TYPE
        
        if scan_type == "static":
            self.stack.setCurrentIndex(2)
            self.page_scan_static.reset_scan()
        elif scan_type == "detecteur":
            self.stack.setCurrentIndex(3)
            self.page_scan_detecteur.reset_scan()
        elif scan_type == "2d":
            self.stack.setCurrentIndex(4)
            self.page_scan_2d.reset_scan()
        elif scan_type == "3d":
            self.stack.setCurrentIndex(5)
            self.page_scan_3d.reset_scan()
    
    def show_historique(self):
        """Affiche historique"""
        self.stack.setCurrentIndex(7)
        self.page_historique.charger_historique()
    
    def show_scan_3d_visualisation(self):
        """Affiche visualisation 3D"""
        self.stack.setCurrentIndex(6)
        self.page_scan_3d_viz.render_3d()
    
    def confirmer_fermeture(self):
        """Confirmation avant fermeture"""
        msg = QMessageBox(self)
        msg.setWindowTitle("Fermer GPR")
        msg.setText("Voulez-vous vraiment quitter ?")
        msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        msg.setDefaultButton(QMessageBox.No)
        
        # Style Cyberpunk pour messagebox
        msg.setStyleSheet("""
            QMessageBox {
                background: #1a1d2e;
                color: #00f5ff;
            }
            QPushButton {
                background: #ff006e;
                color: white;
                border: 2px solid #ff006e;
                border-radius: 5px;
                padding: 8px 15px;
                font-weight: bold;
            }
            QPushButton:hover {
                box-shadow: 0 0 15px rgba(255,0,110,0.8);
            }
        """)
        
        if msg.exec_() == QMessageBox.Yes:
            self.close()