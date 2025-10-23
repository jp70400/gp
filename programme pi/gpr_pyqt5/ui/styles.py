"""
Styles Cyberpunk Sci-Fi pour interface GPR
VERSION CORRIGÉE : Fonds éclaircis pour meilleur contraste
"""

# Couleurs Cyberpunk - FONDS TRÈS ÉCLAIRCIS
CYBER_BG = "#3d4363"          # Fond principal (TRÈS CLAIR)
CYBER_PANEL = "#4a5075"       # Panneaux (TRÈS CLAIR)
CYBER_PINK = "#ff006e"        # Néon rose
CYBER_CYAN = "#00f5ff"        # Néon cyan
CYBER_PURPLE = "#b537f2"      # Néon violet
CYBER_TEXT = "#ffffff"        # Texte blanc
CYBER_GRID = "rgba(0,245,255,0.2)"  # Grille cyan transparente

# Style fenêtre principale
MAIN_WINDOW_STYLE = f"""
    QMainWindow {{
        background: qlineargradient(
            x1:0, y1:0, x2:1, y2:1,
            stop:0 {CYBER_BG},
            stop:1 #1e2438
        );
    }}
"""

# Style widgets généraux
WIDGET_STYLE = f"""
    QWidget {{
        background-color: {CYBER_BG};
        color: {CYBER_TEXT};
        font-family: 'Rajdhani', 'Orbitron', 'Arial';
    }}
"""

# Style boutons principaux (gros boutons menu)
BUTTON_PRIMARY_STYLE = f"""
    QPushButton {{
        background: qlineargradient(
            x1:0, y1:0, x2:1, y2:0,
            stop:0 {CYBER_PANEL},
            stop:1 #363c5c
        );
        color: {CYBER_CYAN};
        border: 2px solid {CYBER_CYAN};
        border-radius: 10px;
        padding: 20px;
        font-size: 22px;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 2px;
    }}
    QPushButton:hover {{
        background: qlineargradient(
            x1:0, y1:0, x2:1, y2:0,
            stop:0 #363c5c,
            stop:1 {CYBER_PANEL}
        );
        border-color: {CYBER_PINK};
        color: {CYBER_PINK};
        box-shadow: 0 0 20px rgba(255,0,110,0.6);
    }}
    QPushButton:pressed {{
        background: {CYBER_PINK};
        color: {CYBER_BG};
        border-color: {CYBER_PINK};
    }}
"""

# Style boutons secondaires (retour, actions)
BUTTON_SECONDARY_STYLE = f"""
    QPushButton {{
        background: {CYBER_PANEL};
        color: {CYBER_CYAN};
        border: 1px solid {CYBER_CYAN};
        border-radius: 5px;
        padding: 10px 20px;
        font-size: 14px;
        font-weight: bold;
    }}
    QPushButton:hover {{
        background: rgba(0,245,255,0.1);
        box-shadow: 0 0 15px rgba(0,245,255,0.4);
    }}
    QPushButton:pressed {{
        background: {CYBER_CYAN};
        color: {CYBER_BG};
    }}
"""

# Style boutons sélectionnés (surbrillance)
BUTTON_SELECTED_STYLE = f"""
    QPushButton {{
        background: qlineargradient(
            x1:0, y1:0, x2:1, y2:0,
            stop:0 {CYBER_PINK},
            stop:1 {CYBER_PURPLE}
        );
        color: {CYBER_TEXT};
        border: 2px solid {CYBER_PINK};
        border-radius: 8px;
        padding: 12px;
        font-size: 16px;
        font-weight: bold;
        box-shadow: 0 0 20px rgba(255,0,110,0.8);
    }}
"""

# Style boutons non-sélectionnés (CONTRASTE AUGMENTÉ)
BUTTON_UNSELECTED_STYLE = f"""
    QPushButton {{
        background: #1a1f3a;
        color: {CYBER_CYAN};
        border: 2px solid {CYBER_CYAN};
        border-radius: 8px;
        padding: 12px;
        font-size: 16px;
        font-weight: bold;
    }}
    QPushButton:hover {{
        background: {CYBER_PANEL};
        border-color: {CYBER_PINK};
        color: {CYBER_PINK};
        box-shadow: 0 0 10px rgba(255,0,110,0.5);
    }}
"""

# Style sliders
SLIDER_STYLE = f"""
    QSlider::groove:horizontal {{
        background: {CYBER_PANEL};
        height: 8px;
        border-radius: 4px;
        border: 1px solid {CYBER_CYAN};
    }}
    QSlider::handle:horizontal {{
        background: qlineargradient(
            x1:0, y1:0, x2:0, y2:1,
            stop:0 {CYBER_PINK},
            stop:1 {CYBER_PURPLE}
        );
        width: 20px;
        height: 20px;
        margin: -6px 0;
        border-radius: 10px;
        border: 2px solid {CYBER_TEXT};
        box-shadow: 0 0 10px rgba(255,0,110,0.8);
    }}
    QSlider::handle:horizontal:hover {{
        box-shadow: 0 0 20px rgba(255,0,110,1.0);
    }}
    QSlider::sub-page:horizontal {{
        background: qlineargradient(
            x1:0, y1:0, x2:1, y2:0,
            stop:0 {CYBER_CYAN},
            stop:1 {CYBER_PURPLE}
        );
        border-radius: 4px;
    }}
"""

# Style labels
LABEL_TITLE_STYLE = f"""
    QLabel {{
        color: {CYBER_CYAN};
        font-size: 24px;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 3px;
        text-shadow: 0 0 10px rgba(0,245,255,0.8);
    }}
"""

LABEL_NORMAL_STYLE = f"""
    QLabel {{
        color: {CYBER_TEXT};
        font-size: 14px;
        font-weight: normal;
    }}
"""

LABEL_VALUE_STYLE = f"""
    QLabel {{
        color: {CYBER_PINK};
        font-size: 20px;
        font-weight: bold;
        text-shadow: 0 0 8px rgba(255,0,110,0.6);
    }}
"""

# Style ComboBox (dropdown)
COMBOBOX_STYLE = f"""
    QComboBox {{
        background: {CYBER_PANEL};
        color: {CYBER_TEXT};
        border: 2px solid {CYBER_CYAN};
        border-radius: 5px;
        padding: 8px;
        font-size: 14px;
        min-width: 200px;
    }}
    QComboBox:hover {{
        border-color: {CYBER_PINK};
        box-shadow: 0 0 10px rgba(255,0,110,0.4);
    }}
    QComboBox::drop-down {{
        border: none;
        width: 30px;
    }}
    QComboBox::down-arrow {{
        image: none;
        border-left: 5px solid transparent;
        border-right: 5px solid transparent;
        border-top: 8px solid {CYBER_CYAN};
        margin-right: 10px;
    }}
    QComboBox QAbstractItemView {{
        background: {CYBER_PANEL};
        color: {CYBER_TEXT};
        border: 2px solid {CYBER_CYAN};
        selection-background-color: {CYBER_PINK};
        selection-color: {CYBER_TEXT};
    }}
"""

# Style GroupBox (FOND PLUS FONCÉ pour lisibilité)
GROUPBOX_STYLE = f"""
    QGroupBox {{
        background: #1a1f3a;
        border: 2px solid {CYBER_CYAN};
        border-radius: 10px;
        margin-top: 15px;
        padding-top: 20px;
        font-size: 16px;
        font-weight: bold;
        color: {CYBER_CYAN};
    }}
    QGroupBox::title {{
        subcontrol-origin: margin;
        subcontrol-position: top left;
        padding: 5px 15px;
        background: {CYBER_PINK};
        color: {CYBER_TEXT};
        border-radius: 5px;
        left: 10px;
        text-shadow: 0 0 8px rgba(255,0,110,0.8);
    }}
"""

# Style ScrollArea
SCROLLAREA_STYLE = f"""
    QScrollArea {{
        background: transparent;
        border: none;
    }}
    QScrollBar:vertical {{
        background: {CYBER_PANEL};
        width: 12px;
        border-radius: 6px;
        border: 1px solid {CYBER_CYAN};
    }}
    QScrollBar::handle:vertical {{
        background: qlineargradient(
            x1:0, y1:0, x2:1, y2:0,
            stop:0 {CYBER_PINK},
            stop:1 {CYBER_PURPLE}
        );
        border-radius: 5px;
        min-height: 20px;
    }}
    QScrollBar::handle:vertical:hover {{
        box-shadow: 0 0 10px rgba(255,0,110,0.8);
    }}
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        height: 0px;
    }}
"""

# Style bouton fermer (croix)
BUTTON_CLOSE_STYLE = f"""
    QPushButton {{
        background: {CYBER_PANEL};
        color: {CYBER_PINK};
        border: 2px solid {CYBER_PINK};
        border-radius: 25px;
        font-size: 20px;
        font-weight: bold;
        padding: 0px;
    }}
    QPushButton:hover {{
        background: {CYBER_PINK};
        color: {CYBER_BG};
        box-shadow: 0 0 20px rgba(255,0,110,0.8);
    }}
    QPushButton:pressed {{
        background: #cc0058;
    }}
"""

# Style bouton démarrer (vert néon)
BUTTON_START_STYLE = f"""
    QPushButton {{
        background: qlineargradient(
            x1:0, y1:0, x2:1, y2:0,
            stop:0 #00ff88,
            stop:1 #00cc66
        );
        color: {CYBER_BG};
        border: 2px solid #00ff88;
        border-radius: 8px;
        padding: 15px 30px;
        font-size: 18px;
        font-weight: bold;
        text-transform: uppercase;
        box-shadow: 0 0 20px rgba(0,255,136,0.6);
    }}
    QPushButton:hover {{
        box-shadow: 0 0 30px rgba(0,255,136,1.0);
    }}
    QPushButton:pressed {{
        background: #00aa55;
    }}
"""

# Style bouton arrêter (rouge néon)
BUTTON_STOP_STYLE = f"""
    QPushButton {{
        background: qlineargradient(
            x1:0, y1:0, x2:1, y2:0,
            stop:0 #ff3366,
            stop:1 #cc0044
        );
        color: {CYBER_TEXT};
        border: 2px solid #ff3366;
        border-radius: 8px;
        padding: 15px 30px;
        font-size: 18px;
        font-weight: bold;
        text-transform: uppercase;
        box-shadow: 0 0 20px rgba(255,51,102,0.6);
    }}
    QPushButton:hover {{
        box-shadow: 0 0 30px rgba(255,51,102,1.0);
    }}
    QPushButton:pressed {{
        background: #990033;
    }}
"""

# Style panel résultats
PANEL_RESULTS_STYLE = f"""
    QWidget {{
        background: rgba(45,50,80,0.9);
        border: 2px solid {CYBER_PINK};
        border-radius: 10px;
        padding: 15px;
    }}
"""

# Style texte résultats
TEXT_RESULTS_STYLE = f"""
    QLabel {{
        color: {CYBER_CYAN};
        font-size: 16px;
        font-weight: bold;
        text-shadow: 0 0 8px rgba(0,245,255,0.6);
    }}
"""