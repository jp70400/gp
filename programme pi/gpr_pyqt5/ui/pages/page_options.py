"""
Page Options - Configuration complète GPR
Design Cyberpunk avec monitoring température + audio + luminosité
VERSION COMPLÈTE INTÉGRÉE
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QSlider, QGroupBox, QScrollArea, QComboBox,
                             QButtonGroup)
from PyQt5.QtCore import Qt, pyqtSlot
from ui.styles import *
import config

class PageOptions(QWidget):
    """Page options complète Cyberpunk avec monitoring"""
    
    def __init__(self, parent_window):
        super().__init__()
        self.parent_window = parent_window
        
        # Labels température (initialisés ici pour éviter erreurs)
        self.label_temp_tx = None
        self.label_temp_rx = None
        self.label_temp_boitier = None
        self.label_alerte_temp = None
        
        self.init_ui()
        
        # Connexion signaux monitoring (si disponible)
        if hasattr(parent_window, 'monitoring_temp'):
            parent_window.monitoring_temp.temperature_update.connect(self.update_temperatures)
            parent_window.monitoring_temp.alerte_70.connect(self.afficher_alerte)
            parent_window.monitoring_temp.critique_80.connect(self.afficher_critique)
    
    def init_ui(self):
        """Initialise interface"""
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {CYBER_BG};
                color: {CYBER_TEXT};
            }}
        """)
        
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(10, 10, 10, 10)
        
        # ═══════════════════════════════════════════════════════════════
        # HEADER
        # ═══════════════════════════════════════════════════════════════
        header = QHBoxLayout()
        
        btn_retour = QPushButton("← RETOUR")
        btn_retour.setStyleSheet(BUTTON_SECONDARY_STYLE)
        btn_retour.setFixedSize(120, 40)
        btn_retour.clicked.connect(self.parent_window.show_menu)
        header.addWidget(btn_retour)
        
        header.addStretch()
        
        titre = QLabel("OPTIONS")
        titre.setStyleSheet(LABEL_TITLE_STYLE)
        header.addWidget(titre)
        
        header.addStretch()
        
        main_layout.addLayout(header)
        
        # ═══════════════════════════════════════════════════════════════
        # SCROLL AREA
        # ═══════════════════════════════════════════════════════════════
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet(SCROLLAREA_STYLE)
        
        options_widget = QWidget()
        options_layout = QVBoxLayout()
        options_layout.setSpacing(15)
        
        # ═══════════════════════════════════════════════════════════════
        # 🌡️ MONITORING TEMPÉRATURE (EN PREMIER)
        # ═══════════════════════════════════════════════════════════════
        
        group_temp = QGroupBox("🌡️ MONITORING TEMPÉRATURE")
        group_temp.setStyleSheet(GROUPBOX_STYLE)
        layout_temp = QVBoxLayout()
        
        # Ligne TX + RX
        ligne_tx_rx = QHBoxLayout()
        
        # TX
        layout_tx_temp = QVBoxLayout()
        label_tx_titre = QLabel("ÉMISSION (TX)")
        label_tx_titre.setStyleSheet(f"color: {CYBER_CYAN}; font-weight: bold; font-size: 12px;")
        label_tx_titre.setAlignment(Qt.AlignCenter)
        layout_tx_temp.addWidget(label_tx_titre)
        
        self.label_temp_tx = QLabel("--°C")
        self.label_temp_tx.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_TEXT};
                font-size: 24px;
                font-weight: bold;
                text-shadow: 0 0 10px rgba(0,245,255,0.6);
                background: {CYBER_PANEL};
                border: 2px solid {CYBER_CYAN};
                border-radius: 8px;
                padding: 8px;
            }}
        """)
        self.label_temp_tx.setAlignment(Qt.AlignCenter)
        self.label_temp_tx.setMinimumHeight(60)
        layout_tx_temp.addWidget(self.label_temp_tx)
        
        ligne_tx_rx.addLayout(layout_tx_temp)
        
        # RX
        layout_rx_temp = QVBoxLayout()
        label_rx_titre = QLabel("RÉCEPTION (RX)")
        label_rx_titre.setStyleSheet(f"color: {CYBER_CYAN}; font-weight: bold; font-size: 12px;")
        label_rx_titre.setAlignment(Qt.AlignCenter)
        layout_rx_temp.addWidget(label_rx_titre)
        
        self.label_temp_rx = QLabel("--°C")
        self.label_temp_rx.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_TEXT};
                font-size: 24px;
                font-weight: bold;
                text-shadow: 0 0 10px rgba(0,245,255,0.6);
                background: {CYBER_PANEL};
                border: 2px solid {CYBER_CYAN};
                border-radius: 8px;
                padding: 8px;
            }}
        """)
        self.label_temp_rx.setAlignment(Qt.AlignCenter)
        self.label_temp_rx.setMinimumHeight(60)
        layout_rx_temp.addWidget(self.label_temp_rx)
        
        ligne_tx_rx.addLayout(layout_rx_temp)
        
        layout_temp.addLayout(ligne_tx_rx)
        
        # Boîtier
        layout_boitier = QVBoxLayout()
        label_boitier_titre = QLabel("BOÎTIER")
        label_boitier_titre.setStyleSheet(f"color: {CYBER_CYAN}; font-weight: bold; font-size: 12px;")
        label_boitier_titre.setAlignment(Qt.AlignCenter)
        layout_boitier.addWidget(label_boitier_titre)
        
        self.label_temp_boitier = QLabel("--°C")
        self.label_temp_boitier.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_TEXT};
                font-size: 20px;
                font-weight: bold;
                text-shadow: 0 0 8px rgba(0,245,255,0.6);
                background: {CYBER_PANEL};
                border: 2px solid {CYBER_CYAN};
                border-radius: 8px;
                padding: 6px;
            }}
        """)
        self.label_temp_boitier.setAlignment(Qt.AlignCenter)
        self.label_temp_boitier.setMinimumHeight(50)
        layout_boitier.addWidget(self.label_temp_boitier)
        
        layout_temp.addLayout(layout_boitier)
        
        # Alerte
        self.label_alerte_temp = QLabel("")
        self.label_alerte_temp.setStyleSheet(f"""
            QLabel {{
                color: #ffaa00;
                font-size: 13px;
                font-weight: bold;
                text-align: center;
                padding: 6px;
                background: rgba(255,170,0,0.1);
                border: 2px solid #ffaa00;
                border-radius: 5px;
            }}
        """)
        self.label_alerte_temp.setAlignment(Qt.AlignCenter)
        self.label_alerte_temp.setVisible(False)
        layout_temp.addWidget(self.label_alerte_temp)
        
        group_temp.setLayout(layout_temp)
        options_layout.addWidget(group_temp)
        
        # ═══════════════════════════════════════════════════════════════
        # 🔊 VOLUME AUDIO
        # ═══════════════════════════════════════════════════════════════
        
        group_audio = QGroupBox("🔊 VOLUME AUDIO")
        group_audio.setStyleSheet(GROUPBOX_STYLE)
        layout_audio = QVBoxLayout()
        
        ligne_volume = QHBoxLayout()
        
        self.slider_volume = QSlider(Qt.Horizontal)
        self.slider_volume.setMinimum(0)
        self.slider_volume.setMaximum(100)
        self.slider_volume.setValue(config.VOLUME)
        self.slider_volume.setStyleSheet(SLIDER_STYLE)
        self.slider_volume.valueChanged.connect(self.on_volume_change)
        ligne_volume.addWidget(self.slider_volume)
        
        self.label_volume = QLabel(f"{config.VOLUME}%")
        self.label_volume.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_PINK};
                font-size: 22px;
                font-weight: bold;
                text-shadow: 0 0 10px rgba(255,0,110,0.8);
                min-width: 70px;
            }}
        """)
        self.label_volume.setAlignment(Qt.AlignCenter)
        ligne_volume.addWidget(self.label_volume)
        
        layout_audio.addLayout(ligne_volume)
        
        # Bouton test
        btn_test_son = QPushButton("🔊 TESTER SON")
        btn_test_son.setStyleSheet(BUTTON_SECONDARY_STYLE)
        btn_test_son.clicked.connect(self.tester_son)
        layout_audio.addWidget(btn_test_son)
        
        group_audio.setLayout(layout_audio)
        options_layout.addWidget(group_audio)
        
        # ═══════════════════════════════════════════════════════════════
        # 💡 LUMINOSITÉ ÉCRAN
        # ═══════════════════════════════════════════════════════════════
        
        group_lum = QGroupBox("💡 LUMINOSITÉ ÉCRAN")
        group_lum.setStyleSheet(GROUPBOX_STYLE)
        layout_lum = QVBoxLayout()
        
        ligne_lum = QHBoxLayout()
        
        self.slider_luminosite = QSlider(Qt.Horizontal)
        self.slider_luminosite.setMinimum(10)
        self.slider_luminosite.setMaximum(100)
        self.slider_luminosite.setValue(config.LUMINOSITE_DEFAUT)
        self.slider_luminosite.setStyleSheet(SLIDER_STYLE)
        self.slider_luminosite.valueChanged.connect(self.on_luminosite_change)
        ligne_lum.addWidget(self.slider_luminosite)
        
        self.label_luminosite = QLabel(f"{config.LUMINOSITE_DEFAUT}%")
        self.label_luminosite.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_PINK};
                font-size: 22px;
                font-weight: bold;
                text-shadow: 0 0 10px rgba(255,0,110,0.8);
                min-width: 70px;
            }}
        """)
        self.label_luminosite.setAlignment(Qt.AlignCenter)
        ligne_lum.addWidget(self.label_luminosite)
        
        layout_lum.addLayout(ligne_lum)
        
        group_lum.setLayout(layout_lum)
        options_layout.addWidget(group_lum)
        
        # ═══════════════════════════════════════════════════════════════
        # TYPE DE SCAN
        # ═══════════════════════════════════════════════════════════════
        
        group_scan = QGroupBox("▣ TYPE DE SCAN")
        group_scan.setStyleSheet(GROUPBOX_STYLE)
        layout_scan = QHBoxLayout()
        
        self.btn_group_scan = QButtonGroup()
        
        self.btn_static = QPushButton("Static")
        self.btn_static.setCheckable(True)
        self.btn_static.clicked.connect(lambda: self.select_scan_type("static"))
        self.btn_group_scan.addButton(self.btn_static)
        layout_scan.addWidget(self.btn_static)
        
        self.btn_detecteur = QPushButton("Détecteur")
        self.btn_detecteur.setCheckable(True)
        self.btn_detecteur.clicked.connect(lambda: self.select_scan_type("detecteur"))
        self.btn_group_scan.addButton(self.btn_detecteur)
        layout_scan.addWidget(self.btn_detecteur)
        
        self.btn_2d = QPushButton("2D")
        self.btn_2d.setCheckable(True)
        self.btn_2d.clicked.connect(lambda: self.select_scan_type("2d"))
        self.btn_group_scan.addButton(self.btn_2d)
        layout_scan.addWidget(self.btn_2d)
        
        self.btn_3d = QPushButton("3D")
        self.btn_3d.setCheckable(True)
        self.btn_3d.clicked.connect(lambda: self.select_scan_type("3d"))
        self.btn_group_scan.addButton(self.btn_3d)
        layout_scan.addWidget(self.btn_3d)
        
        self.update_scan_buttons()
        
        group_scan.setLayout(layout_scan)
        options_layout.addWidget(group_scan)
        
        # ═══════════════════════════════════════════════════════════════
        # FRÉQUENCE
        # ═══════════════════════════════════════════════════════════════
        
        group_freq = QGroupBox("◉ FRÉQUENCE")
        group_freq.setStyleSheet(GROUPBOX_STYLE)
        layout_freq = QHBoxLayout()
        
        self.btn_group_freq = QButtonGroup()
        
        self.btn_433 = QPushButton("433 MHz")
        self.btn_433.setCheckable(True)
        self.btn_433.clicked.connect(lambda: self.select_freq(433))
        self.btn_group_freq.addButton(self.btn_433)
        layout_freq.addWidget(self.btn_433)
        
        self.btn_868 = QPushButton("868 MHz")
        self.btn_868.setCheckable(True)
        self.btn_868.clicked.connect(lambda: self.select_freq(868))
        self.btn_group_freq.addButton(self.btn_868)
        layout_freq.addWidget(self.btn_868)
        
        layout_freq.addStretch()
        
        self.update_freq_buttons()
        
        group_freq.setLayout(layout_freq)
        options_layout.addWidget(group_freq)
        
        # ═══════════════════════════════════════════════════════════════
        # TYPE DE ROCHE
        # ═══════════════════════════════════════════════════════════════
        
        group_roche = QGroupBox("⛰ TYPE DE ROCHE")
        group_roche.setStyleSheet(GROUPBOX_STYLE)
        layout_roche = QVBoxLayout()
        
        self.combo_roche = QComboBox()
        self.combo_roche.setStyleSheet(COMBOBOX_STYLE)
        
        for key, roche in config.ROCHES_DATABASE.items():
            vitesse_ms = roche['vitesse'] / 1e6
            self.combo_roche.addItem(f"{key} ({vitesse_ms:.2f} m/µs)", key)
        
        index = self.combo_roche.findData(config.ROCHE_ACTUELLE)
        if index >= 0:
            self.combo_roche.setCurrentIndex(index)
        
        self.combo_roche.currentIndexChanged.connect(self.update_roche)
        layout_roche.addWidget(self.combo_roche)
        
        group_roche.setLayout(layout_roche)
        options_layout.addWidget(group_roche)
        
        # ═══════════════════════════════════════════════════════════════
        # FIN OPTIONS - Ajout au scroll
        # ═══════════════════════════════════════════════════════════════
        
        options_widget.setLayout(options_layout)
        scroll.setWidget(options_widget)
        main_layout.addWidget(scroll)
        
        self.setLayout(main_layout)
    
    # ═══════════════════════════════════════════════════════════════════
    # GESTION TEMPÉRATURE
    # ═══════════════════════════════════════════════════════════════════
    
    @pyqtSlot(dict)
    def update_temperatures(self, temps):
        """Mise à jour affichage températures"""
        temp_tx = temps.get('tx', 0)
        temp_rx = temps.get('rx', 0)
        temp_boitier = temps.get('boitier', 0)
        
        # TX
        self.label_temp_tx.setText(f"{temp_tx:.1f}°C")
        if temp_tx >= 80:
            self.label_temp_tx.setStyleSheet(f"""
                QLabel {{
                    color: white;
                    font-size: 24px;
                    font-weight: bold;
                    background: #ff0000;
                    border: 3px solid #ff0000;
                    border-radius: 8px;
                    padding: 8px;
                }}
            """)
        elif temp_tx >= 70:
            self.label_temp_tx.setStyleSheet(f"""
                QLabel {{
                    color: white;
                    font-size: 24px;
                    font-weight: bold;
                    background: #ff8800;
                    border: 2px solid #ffaa00;
                    border-radius: 8px;
                    padding: 8px;
                }}
            """)
        else:
            self.label_temp_tx.setStyleSheet(f"""
                QLabel {{
                    color: {CYBER_TEXT};
                    font-size: 24px;
                    font-weight: bold;
                    text-shadow: 0 0 10px rgba(0,245,255,0.6);
                    background: {CYBER_PANEL};
                    border: 2px solid {CYBER_CYAN};
                    border-radius: 8px;
                    padding: 8px;
                }}
            """)
        
        # RX
        self.label_temp_rx.setText(f"{temp_rx:.1f}°C")
        if temp_rx >= 80:
            self.label_temp_rx.setStyleSheet(f"""
                QLabel {{
                    color: white;
                    font-size: 24px;
                    font-weight: bold;
                    background: #ff0000;
                    border: 3px solid #ff0000;
                    border-radius: 8px;
                    padding: 8px;
                }}
            """)
        elif temp_rx >= 70:
            self.label_temp_rx.setStyleSheet(f"""
                QLabel {{
                    color: white;
                    font-size: 24px;
                    font-weight: bold;
                    background: #ff8800;
                    border: 2px solid #ffaa00;
                    border-radius: 8px;
                    padding: 8px;
                }}
            """)
        else:
            self.label_temp_rx.setStyleSheet(f"""
                QLabel {{
                    color: {CYBER_TEXT};
                    font-size: 24px;
                    font-weight: bold;
                    text-shadow: 0 0 10px rgba(0,245,255,0.6);
                    background: {CYBER_PANEL};
                    border: 2px solid {CYBER_CYAN};
                    border-radius: 8px;
                    padding: 8px;
                }}
            """)
        
        # Boîtier
        self.label_temp_boitier.setText(f"{temp_boitier:.1f}°C")
        
        print(f"🌡️ Températures mises à jour : TX={temp_tx:.1f}°C, RX={temp_rx:.1f}°C, Boîtier={temp_boitier:.1f}°C")
    
    @pyqtSlot(str, float)
    def afficher_alerte(self, module, temperature):
        """Affiche alerte 70°C"""
        module_nom = {
            'tx': 'ÉMISSION (TX)',
            'rx': 'RÉCEPTION (RX)',
            'boitier': 'BOÎTIER'
        }.get(module, module.upper())
        
        self.label_alerte_temp.setText(
            f"⚠️ ALERTE 70°C : {module_nom} = {temperature:.1f}°C"
        )
        self.label_alerte_temp.setVisible(True)
        
        # Son alerte
        if hasattr(self.parent_window, 'audio_manager'):
            self.parent_window.audio_manager.bip_alerte_temperature()
        
        print(f"⚠️ ALERTE 70°C : {module_nom} = {temperature:.1f}°C")
    
    @pyqtSlot(str, float)
    def afficher_critique(self, module, temperature):
        """Affiche alerte critique 80°C"""
        module_nom = {
            'tx': 'ÉMISSION (TX)',
            'rx': 'RÉCEPTION (RX)',
            'boitier': 'BOÎTIER'
        }.get(module, module.upper())
        
        self.label_alerte_temp.setText(
            f"🚨 CRITIQUE 80°C : {module_nom} = {temperature:.1f}°C\n"
            f"ARRÊT D'URGENCE DÉCLENCHÉ !"
        )
        self.label_alerte_temp.setStyleSheet(f"""
            QLabel {{
                color: white;
                font-size: 14px;
                font-weight: bold;
                text-align: center;
                padding: 8px;
                background: #ff0000;
                border: 3px solid #ff0000;
                border-radius: 5px;
            }}
        """)
        self.label_alerte_temp.setVisible(True)
        
        # Son critique
        if hasattr(self.parent_window, 'audio_manager'):
            self.parent_window.audio_manager.bip_critique_temperature()
        
        print(f"🚨 CRITIQUE 80°C : {module_nom} = {temperature:.1f}°C")
    
    # ═══════════════════════════════════════════════════════════════════
    # GESTION AUDIO
    # ═══════════════════════════════════════════════════════════════════
    
    def on_volume_change(self, value):
        """Changement volume"""
        self.label_volume.setText(f"{value}%")
        config.VOLUME = value
        config.SON = value
        
        if hasattr(self.parent_window, 'audio_manager'):
            self.parent_window.audio_manager.set_volume(value)
            print(f"🔊 Volume réglé : {value}%")
    
    def tester_son(self):
        """Test son"""
        if hasattr(self.parent_window, 'audio_manager'):
            self.parent_window.audio_manager.bip_succes()
            print("🔊 Test son")
    
    # ═══════════════════════════════════════════════════════════════════
    # GESTION LUMINOSITÉ
    # ═══════════════════════════════════════════════════════════════════
    
    def on_luminosite_change(self, value):
        """Changement luminosité"""
        self.label_luminosite.setText(f"{value}%")
        config.LUMINOSITE_DEFAUT = value
        
        if hasattr(self.parent_window, 'luminosite_manager'):
            self.parent_window.luminosite_manager.set_luminosite(value)
            print(f"💡 Luminosité réglée : {value}%")
    
    # ═══════════════════════════════════════════════════════════════════
    # AUTRES MÉTHODES
    # ═══════════════════════════════════════════════════════════════════
    
    def select_scan_type(self, scan_type):
        """Sélection type scan"""
        config.SCAN_TYPE = scan_type
        self.update_scan_buttons()
        print(f"📡 Type scan : {scan_type}")
    
    def update_scan_buttons(self):
        """Mise à jour boutons scan"""
        if config.SCAN_TYPE == "static":
            self.btn_static.setStyleSheet(BUTTON_SELECTED_STYLE)
            self.btn_detecteur.setStyleSheet(BUTTON_UNSELECTED_STYLE)
            self.btn_2d.setStyleSheet(BUTTON_UNSELECTED_STYLE)
            self.btn_3d.setStyleSheet(BUTTON_UNSELECTED_STYLE)
        elif config.SCAN_TYPE == "detecteur":
            self.btn_static.setStyleSheet(BUTTON_UNSELECTED_STYLE)
            self.btn_detecteur.setStyleSheet(BUTTON_SELECTED_STYLE)
            self.btn_2d.setStyleSheet(BUTTON_UNSELECTED_STYLE)
            self.btn_3d.setStyleSheet(BUTTON_UNSELECTED_STYLE)
        elif config.SCAN_TYPE == "2d":
            self.btn_static.setStyleSheet(BUTTON_UNSELECTED_STYLE)
            self.btn_detecteur.setStyleSheet(BUTTON_UNSELECTED_STYLE)
            self.btn_2d.setStyleSheet(BUTTON_SELECTED_STYLE)
            self.btn_3d.setStyleSheet(BUTTON_UNSELECTED_STYLE)
        elif config.SCAN_TYPE == "3d":
            self.btn_static.setStyleSheet(BUTTON_UNSELECTED_STYLE)
            self.btn_detecteur.setStyleSheet(BUTTON_UNSELECTED_STYLE)
            self.btn_2d.setStyleSheet(BUTTON_UNSELECTED_STYLE)
            self.btn_3d.setStyleSheet(BUTTON_SELECTED_STYLE)
    
    def select_freq(self, freq):
        """Sélection fréquence"""
        config.FREQUENCE_MHZ = freq
        self.update_freq_buttons()
        print(f"📡 Fréquence : {freq} MHz")
    
    def update_freq_buttons(self):
        """Mise à jour boutons fréquence"""
        if config.FREQUENCE_MHZ == 433:
            self.btn_433.setStyleSheet(BUTTON_SELECTED_STYLE)
            self.btn_868.setStyleSheet(BUTTON_UNSELECTED_STYLE)
        else:
            self.btn_433.setStyleSheet(BUTTON_UNSELECTED_STYLE)
            self.btn_868.setStyleSheet(BUTTON_SELECTED_STYLE)
    
    def update_roche(self, index):
        """Mise à jour type roche"""
        config.ROCHE_ACTUELLE = self.combo_roche.itemData(index)
        print(f"⛰ Roche : {config.ROCHE_ACTUELLE}")
