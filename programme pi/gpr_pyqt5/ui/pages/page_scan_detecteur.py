"""
Page Scan Détecteur Continu - Mode détection permanente
Identique au Static mais scan continu
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPainter, QColor, QLinearGradient
from ui.styles import *
import numpy as np
import config

class PageScanDetecteur(QWidget):
    """Page Détecteur Continu Cyberpunk"""
    
    def __init__(self, parent_window):
        super().__init__()
        self.parent_window = parent_window
        self.scanning = False
        self.detection_level = 0
        self.taille_cavite = 0
        self.profondeur_cavite = 0
        self.distance_max = 0
        self.init_ui()
        
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_detection)
    
    def init_ui(self):
        """Initialise interface"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(10, 10, 10, 10)
        
        # === HEADER ===
        header = QHBoxLayout()
        
        btn_retour = QPushButton("← RETOUR")
        btn_retour.setStyleSheet(BUTTON_SECONDARY_STYLE)
        btn_retour.setFixedSize(120, 40)
        btn_retour.clicked.connect(self.retour_menu)
        header.addWidget(btn_retour)
        
        header.addStretch()
        
        titre = QLabel("DÉTECTEUR CONTINU")
        titre.setStyleSheet(LABEL_TITLE_STYLE)
        header.addWidget(titre)
        
        header.addStretch()
        
        main_layout.addLayout(header)
        
        # === RÉSULTATS ===
        self.label_resultats = QLabel("En attente de scan...")
        self.label_resultats.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_CYAN};
                font-size: 16px;
                font-weight: bold;
                text-align: center;
                padding: 15px;
                background: rgba(26,29,46,0.8);
                border: 2px solid {CYBER_CYAN};
                border-radius: 8px;
                text-shadow: 0 0 10px rgba(0,245,255,0.8);
            }}
        """)
        self.label_resultats.setAlignment(Qt.AlignCenter)
        self.label_resultats.setMinimumHeight(80)
        main_layout.addWidget(self.label_resultats)
        
        main_layout.addSpacing(30)
        
        # === BARRE DÉTECTION ===
        detection_layout = QVBoxLayout()
        
        label_barre = QLabel("DÉTECTION CONTINUE")
        label_barre.setStyleSheet(LABEL_VALUE_STYLE)
        label_barre.setAlignment(Qt.AlignCenter)
        detection_layout.addWidget(label_barre)
        
        self.barre_detection = BarreDetectionCyberpunk()
        self.barre_detection.setMinimumHeight(100)
        detection_layout.addWidget(self.barre_detection)
        
        self.label_pourcent = QLabel("0%")
        self.label_pourcent.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_PINK};
                font-size: 32px;
                font-weight: bold;
                text-shadow: 0 0 15px rgba(255,0,110,1.0);
            }}
        """)
        self.label_pourcent.setAlignment(Qt.AlignCenter)
        detection_layout.addWidget(self.label_pourcent)
        
        main_layout.addLayout(detection_layout)
        
        main_layout.addStretch()
        
        # === BOUTONS CONTRÔLE ===
        controls = QHBoxLayout()
        
        self.btn_demarrer = QPushButton("▶ DÉMARRER")
        self.btn_demarrer.setStyleSheet(BUTTON_START_STYLE)
        self.btn_demarrer.setMinimumHeight(60)
        self.btn_demarrer.clicked.connect(self.toggle_scan)
        controls.addWidget(self.btn_demarrer)
        
        self.btn_arreter = QPushButton("⏹ ARRÊTER")
        self.btn_arreter.setStyleSheet(BUTTON_STOP_STYLE)
        self.btn_arreter.setMinimumHeight(60)
        self.btn_arreter.setEnabled(False)
        self.btn_arreter.clicked.connect(self.toggle_scan)
        controls.addWidget(self.btn_arreter)
        
        main_layout.addLayout(controls)
        
        self.setLayout(main_layout)
    
    def toggle_scan(self):
        """Démarre/arrête scan"""
        if not self.scanning:
            self.scanning = True
            self.btn_demarrer.setEnabled(False)
            self.btn_arreter.setEnabled(True)
            self.label_resultats.setText("⚡ DÉTECTION CONTINUE...")
            self.timer.start(50)  # Plus rapide (50ms)
        else:
            self.scanning = False
            self.btn_demarrer.setEnabled(True)
            self.btn_arreter.setEnabled(False)
            self.timer.stop()
            self.afficher_resultats_finaux()
    
    def update_detection(self):
        """Mise à jour continue"""
        self.detection_level = int(50 + 40 * np.sin(np.random.rand() * 10))
        self.detection_level = max(0, min(100, self.detection_level))
        
        if self.detection_level > 70:
            self.taille_cavite = int(8 + np.random.rand() * 20)
            self.profondeur_cavite = int(20 + np.random.rand() * 60)
        
        self.distance_max = max(self.distance_max, self.profondeur_cavite)
        
        self.barre_detection.set_level(self.detection_level)
        self.label_pourcent.setText(f"{self.detection_level}%")
        
        if self.detection_level > 70:
            self.label_resultats.setText(
                f"◉ CAVITÉ DÉTECTÉE !\n"
                f"Taille: {self.taille_cavite} cm | Profondeur: {self.profondeur_cavite} cm"
            )
            self.label_resultats.setStyleSheet(f"""
                QLabel {{
                    color: {CYBER_PINK};
                    font-size: 18px;
                    font-weight: bold;
                    text-align: center;
                    padding: 15px;
                    background: rgba(255,0,110,0.2);
                    border: 2px solid {CYBER_PINK};
                    border-radius: 8px;
                    text-shadow: 0 0 15px rgba(255,0,110,1.0);
                }}
            """)
    
    def afficher_resultats_finaux(self):
        """Affiche résultats finaux"""
        self.label_resultats.setText(
            f"✓ DÉTECTION ARRÊTÉE\n"
            f"Dernière cavité: {self.taille_cavite} cm @ {self.profondeur_cavite} cm\n"
            f"📍 Distance max: {self.distance_max} cm"
        )
    
    def reset_scan(self):
        """Réinitialise"""
        self.scanning = False
        self.detection_level = 0
        self.taille_cavite = 0
        self.profondeur_cavite = 0
        self.distance_max = 0
        self.barre_detection.set_level(0)
        self.label_pourcent.setText("0%")
        self.label_resultats.setText("En attente de scan...")
        self.btn_demarrer.setEnabled(True)
        self.btn_arreter.setEnabled(False)
    
    def retour_menu(self):
        """Retour menu"""
        if self.scanning:
            self.toggle_scan()
        self.parent_window.show_menu()


class BarreDetectionCyberpunk(QWidget):
    """Barre de détection Cyberpunk"""
    
    def __init__(self):
        super().__init__()
        self.level = 0
    
    def set_level(self, level):
        self.level = level
        self.update()
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        w = self.width()
        h = self.height()
        
        painter.fillRect(0, 0, w, h, QColor("#1a1d2e"))
        painter.setPen(QColor(CYBER_CYAN))
        painter.drawRect(0, 0, w-1, h-1)
        
        if self.level > 0:
            fill_w = int(w * self.level / 100)
            gradient = QLinearGradient(0, 0, fill_w, 0)
            
            if self.level < 40:
                gradient.setColorAt(0, QColor("#00f5ff"))
                gradient.setColorAt(1, QColor("#00cc99"))
            elif self.level < 70:
                gradient.setColorAt(0, QColor("#00cc99"))
                gradient.setColorAt(1, QColor("#ffaa00"))
            else:
                gradient.setColorAt(0, QColor("#ffaa00"))
                gradient.setColorAt(1, QColor("#ff006e"))
            
            painter.fillRect(2, 2, fill_w-4, h-4, gradient)