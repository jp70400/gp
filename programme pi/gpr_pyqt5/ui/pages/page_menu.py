"""
Page Menu Principal - Design Cyberpunk Sci-Fi
3 boutons: OPTIONS / SCAN / HISTORIQUE + croix fermeture
VERSION CORRIGÉE : Fond plus clair
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QSpacerItem, QSizePolicy)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from ui.styles import (CYBER_BG, CYBER_PANEL, BUTTON_PRIMARY_STYLE, BUTTON_CLOSE_STYLE,
                      CYBER_CYAN, CYBER_PINK, CYBER_TEXT)

class PageMenu(QWidget):
    """Page menu principal Cyberpunk"""
    
    def __init__(self, parent_window):
        super().__init__()
        self.parent_window = parent_window
        self.init_ui()
    
    def init_ui(self):
        """Initialise interface Cyberpunk"""
        # ⭐ FOND PLUS CLAIR
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {CYBER_BG};
                color: {CYBER_TEXT};
            }}
        """)
        
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # === HEADER avec titre + croix ===
        header = QHBoxLayout()
        
        # Titre Cyberpunk avec effet néon
        titre = QLabel("◢ GPR SYSTEM v1.0 ◣")
        titre.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_CYAN};
                font-size: 28px;
                font-weight: bold;
                text-transform: uppercase;
                letter-spacing: 4px;
                text-shadow: 
                    0 0 10px rgba(0,245,255,1.0),
                    0 0 20px rgba(0,245,255,0.8),
                    0 0 30px rgba(0,245,255,0.6);
                padding: 10px;
            }}
        """)
        titre.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        header.addWidget(titre)
        
        header.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))
        
        # Bouton fermer (croix)
        btn_fermer = QPushButton("✕")
        btn_fermer.setFixedSize(50, 50)
        btn_fermer.setStyleSheet(BUTTON_CLOSE_STYLE)
        btn_fermer.clicked.connect(self.parent_window.confirmer_fermeture)
        header.addWidget(btn_fermer)
        
        main_layout.addLayout(header)
        
        # Sous-titre Cyberpunk
        sous_titre = QLabel("DÉTECTION DE CAVITÉS // UNDERGROUND SCANNER")
        sous_titre.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_PINK};
                font-size: 14px;
                letter-spacing: 2px;
                text-shadow: 0 0 8px rgba(255,0,110,0.6);
            }}
        """)
        sous_titre.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(sous_titre)
        
        # === SPACER TOP ===
        main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        # === BOUTONS PRINCIPAUX CYBERPUNK ===
        
        # Bouton OPTIONS
        btn_options = QPushButton("⚙ OPTIONS")
        btn_options.setMinimumHeight(100)
        btn_options.setStyleSheet(BUTTON_PRIMARY_STYLE)
        btn_options.clicked.connect(self.parent_window.show_options)
        main_layout.addWidget(btn_options)
        
        # Bouton SCAN
        btn_scan = QPushButton("◉ SCAN")
        btn_scan.setMinimumHeight(100)
        btn_scan.setStyleSheet(BUTTON_PRIMARY_STYLE)
        btn_scan.clicked.connect(self.parent_window.show_scan)
        main_layout.addWidget(btn_scan)
        
        # Bouton HISTORIQUE
        btn_historique = QPushButton("▣ HISTORIQUE")
        btn_historique.setMinimumHeight(100)
        btn_historique.setStyleSheet(BUTTON_PRIMARY_STYLE)
        btn_historique.clicked.connect(self.parent_window.show_historique)
        main_layout.addWidget(btn_historique)
        
        # === SPACER BOTTOM ===
        main_layout.addSpacerItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))
        
        # === FOOTER - Status Cyberpunk ===
        footer = QHBoxLayout()
        
        # Status gauche
        status_left = QLabel("⚡ SYSTEM READY")
        status_left.setStyleSheet(f"""
            QLabel {{
                color: #00ff88;
                font-size: 12px;
                font-weight: bold;
                text-shadow: 0 0 8px rgba(0,255,136,0.8);
            }}
        """)
        footer.addWidget(status_left)
        
        footer.addSpacerItem(QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))
        
        # Status droite
        status_right = QLabel("v1.0 // CYBERPUNK")
        status_right.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_PINK};
                font-size: 11px;
                text-shadow: 0 0 6px rgba(255,0,110,0.6);
            }}
        """)
        footer.addWidget(status_right)
        
        main_layout.addLayout(footer)
        
        self.setLayout(main_layout)