"""
═══════════════════════════════════════════════════════════════════════
    WIDGET MONITORING SYSTÈME
═══════════════════════════════════════════════════════════════════════
    
    Widget à ajouter dans page_options.py qui affiche :
    - Températures TX/RX/Boîtier avec alarmes
    - Barre volume fonctionnelle
    - Barre luminosité fonctionnelle
    
═══════════════════════════════════════════════════════════════════════
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QSlider, QGroupBox, QPushButton)
from PyQt5.QtCore import Qt, pyqtSlot
from ui.styles import *
import config

class WidgetMonitoringSysteme(QWidget):
    """Widget monitoring température + audio + luminosité"""
    
    def __init__(self, monitoring_temp, audio_manager, luminosite_manager):
        super().__init__()
        
        self.monitoring_temp = monitoring_temp
        self.audio_manager = audio_manager
        self.luminosite_manager = luminosite_manager
        
        self.init_ui()
        
        # Connexion signaux température
        self.monitoring_temp.temperature_update.connect(self.update_temperatures)
        self.monitoring_temp.alerte_70.connect(self.afficher_alerte)
        self.monitoring_temp.critique_80.connect(self.afficher_critique)
    
    def init_ui(self):
        """Initialise interface"""
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)
        
        # ═══════════════════════════════════════════════════════════════
        # MONITORING TEMPÉRATURE
        # ═══════════════════════════════════════════════════════════════
        
        group_temp = QGroupBox("🌡️ MONITORING TEMPÉRATURE")
        group_temp.setStyleSheet(GROUPBOX_STYLE)
        layout_temp = QVBoxLayout()
        
        # Ligne 1: TX + RX
        ligne1 = QHBoxLayout()
        
        # TX
        layout_tx = QVBoxLayout()
        label_tx_titre = QLabel("ÉMISSION (TX)")
        label_tx_titre.setStyleSheet(f"color: {CYBER_CYAN}; font-weight: bold;")
        label_tx_titre.setAlignment(Qt.AlignCenter)
        layout_tx.addWidget(label_tx_titre)
        
        self.label_temp_tx = QLabel("--°C")
        self.label_temp_tx.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_TEXT};
                font-size: 28px;
                font-weight: bold;
                text-shadow: 0 0 10px rgba(0,245,255,0.6);
                background: {CYBER_PANEL};
                border: 2px solid {CYBER_CYAN};
                border-radius: 8px;
                padding: 10px;
            }}
        """)
        self.label_temp_tx.setAlignment(Qt.AlignCenter)
        self.label_temp_tx.setMinimumHeight(70)
        layout_tx.addWidget(self.label_temp_tx)
        
        ligne1.addLayout(layout_tx)
        
        # RX
        layout_rx = QVBoxLayout()
        label_rx_titre = QLabel("RÉCEPTION (RX)")
        label_rx_titre.setStyleSheet(f"color: {CYBER_CYAN}; font-weight: bold;")
        label_rx_titre.setAlignment(Qt.AlignCenter)
        layout_rx.addWidget(label_rx_titre)
        
        self.label_temp_rx = QLabel("--°C")
        self.label_temp_rx.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_TEXT};
                font-size: 28px;
                font-weight: bold;
                text-shadow: 0 0 10px rgba(0,245,255,0.6);
                background: {CYBER_PANEL};
                border: 2px solid {CYBER_CYAN};
                border-radius: 8px;
                padding: 10px;
            }}
        """)
        self.label_temp_rx.setAlignment(Qt.AlignCenter)
        self.label_temp_rx.setMinimumHeight(70)
        layout_rx.addWidget(self.label_temp_rx)
        
        ligne1.addLayout(layout_rx)
        
        layout_temp.addLayout(ligne1)
        
        # Ligne 2: Boîtier
        ligne2 = QHBoxLayout()
        
        layout_boitier = QVBoxLayout()
        label_boitier_titre = QLabel("BOÎTIER")
        label_boitier_titre.setStyleSheet(f"color: {CYBER_CYAN}; font-weight: bold;")
        label_boitier_titre.setAlignment(Qt.AlignCenter)
        layout_boitier.addWidget(label_boitier_titre)
        
        self.label_temp_boitier = QLabel("--°C")
        self.label_temp_boitier.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_TEXT};
                font-size: 24px;
                font-weight: bold;
                text-shadow: 0 0 8px rgba(0,245,255,0.6);
                background: {CYBER_PANEL};
                border: 2px solid {CYBER_CYAN};
                border-radius: 8px;
                padding: 8px;
            }}
        """)
        self.label_temp_boitier.setAlignment(Qt.AlignCenter)
        self.label_temp_boitier.setMinimumHeight(60)
        layout_boitier.addWidget(self.label_temp_boitier)
        
        ligne2.addLayout(layout_boitier)
        
        layout_temp.addLayout(ligne2)
        
        # Alertes
        self.label_alerte_temp = QLabel("")
        self.label_alerte_temp.setStyleSheet(f"""
            QLabel {{
                color: #ffaa00;
                font-size: 14px;
                font-weight: bold;
                text-align: center;
                padding: 8px;
                background: rgba(255,170,0,0.1);
                border: 2px solid #ffaa00;
                border-radius: 5px;
            }}
        """)
        self.label_alerte_temp.setAlignment(Qt.AlignCenter)
        self.label_alerte_temp.setVisible(False)
        layout_temp.addWidget(self.label_alerte_temp)
        
        group_temp.setLayout(layout_temp)
        main_layout.addWidget(group_temp)
        
        # ═══════════════════════════════════════════════════════════════
        # VOLUME AUDIO
        # ═══════════════════════════════════════════════════════════════
        
        group_audio = QGroupBox("🔊 VOLUME AUDIO")
        group_audio.setStyleSheet(GROUPBOX_STYLE)
        layout_audio = QVBoxLayout()
        
        ligne_volume = QHBoxLayout()
        
        self.slider_volume = QSlider(Qt.Horizontal)
        self.slider_volume.setMinimum(0)
        self.slider_volume.setMaximum(100)
        self.slider_volume.setValue(config.VOLUME_DEFAUT)
        self.slider_volume.setStyleSheet(SLIDER_STYLE)
        self.slider_volume.valueChanged.connect(self.on_volume_change)
        ligne_volume.addWidget(self.slider_volume)
        
        self.label_volume = QLabel(f"{config.VOLUME_DEFAUT}%")
        self.label_volume.setStyleSheet(LABEL_VALUE_STYLE)
        self.label_volume.setMinimumWidth(70)
        self.label_volume.setAlignment(Qt.AlignCenter)
        ligne_volume.addWidget(self.label_volume)
        
        layout_audio.addLayout(ligne_volume)
        
        # Bouton test son
        btn_test_son = QPushButton("🔊 TESTER SON")
        btn_test_son.setStyleSheet(BUTTON_SECONDARY_STYLE)
        btn_test_son.clicked.connect(self.tester_son)
        layout_audio.addWidget(btn_test_son)
        
        group_audio.setLayout(layout_audio)
        main_layout.addWidget(group_audio)
        
        # ═══════════════════════════════════════════════════════════════
        # LUMINOSITÉ ÉCRAN
        # ═══════════════════════════════════════════════════════════════
        
        group_lum = QGroupBox("💡 LUMINOSITÉ ÉCRAN")
        group_lum.setStyleSheet(GROUPBOX_STYLE)
        layout_lum = QVBoxLayout()
        
        ligne_lum = QHBoxLayout()
        
        self.slider_luminosite = QSlider(Qt.Horizontal)
        self.slider_luminosite.setMinimum(10)   # Min 10% pour éviter écran noir
        self.slider_luminosite.setMaximum(100)
        self.slider_luminosite.setValue(config.LUMINOSITE_DEFAUT)
        self.slider_luminosite.setStyleSheet(SLIDER_STYLE)
        self.slider_luminosite.valueChanged.connect(self.on_luminosite_change)
        ligne_lum.addWidget(self.slider_luminosite)
        
        self.label_luminosite = QLabel(f"{config.LUMINOSITE_DEFAUT}%")
        self.label_luminosite.setStyleSheet(LABEL_VALUE_STYLE)
        self.label_luminosite.setMinimumWidth(70)
        self.label_luminosite.setAlignment(Qt.AlignCenter)
        ligne_lum.addWidget(self.label_luminosite)
        
        layout_lum.addLayout(ligne_lum)
        
        group_lum.setLayout(layout_lum)
        main_layout.addWidget(group_lum)
        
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
                    font-size: 28px;
                    font-weight: bold;
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #ff0000, stop:1 #cc0000);
                    border: 3px solid #ff0000;
                    border-radius: 8px;
                    padding: 10px;
                    animation: blink 0.5s infinite;
                }}
            """)
        elif temp_tx >= 70:
            self.label_temp_tx.setStyleSheet(f"""
                QLabel {{
                    color: white;
                    font-size: 28px;
                    font-weight: bold;
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #ff8800, stop:1 #ffaa00);
                    border: 2px solid #ffaa00;
                    border-radius: 8px;
                    padding: 10px;
                }}
            """)
        else:
            self.label_temp_tx.setStyleSheet(f"""
                QLabel {{
                    color: {CYBER_TEXT};
                    font-size: 28px;
                    font-weight: bold;
                    text-shadow: 0 0 10px rgba(0,245,255,0.6);
                    background: {CYBER_PANEL};
                    border: 2px solid {CYBER_CYAN};
                    border-radius: 8px;
                    padding: 10px;
                }}
            """)
        
        # RX
        self.label_temp_rx.setText(f"{temp_rx:.1f}°C")
        if temp_rx >= 80:
            self.label_temp_rx.setStyleSheet(f"""
                QLabel {{
                    color: white;
                    font-size: 28px;
                    font-weight: bold;
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #ff0000, stop:1 #cc0000);
                    border: 3px solid #ff0000;
                    border-radius: 8px;
                    padding: 10px;
                }}
            """)
        elif temp_rx >= 70:
            self.label_temp_rx.setStyleSheet(f"""
                QLabel {{
                    color: white;
                    font-size: 28px;
                    font-weight: bold;
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #ff8800, stop:1 #ffaa00);
                    border: 2px solid #ffaa00;
                    border-radius: 8px;
                    padding: 10px;
                }}
            """)
        else:
            self.label_temp_rx.setStyleSheet(f"""
                QLabel {{
                    color: {CYBER_TEXT};
                    font-size: 28px;
                    font-weight: bold;
                    text-shadow: 0 0 10px rgba(0,245,255,0.6);
                    background: {CYBER_PANEL};
                    border: 2px solid {CYBER_CYAN};
                    border-radius: 8px;
                    padding: 10px;
                }}
            """)
        
        # Boîtier
        self.label_temp_boitier.setText(f"{temp_boitier:.1f}°C")
    
    @pyqtSlot(str, float)
    def afficher_alerte(self, module, temperature):
        """Affiche alerte 70°C"""
        module_nom = {
            'tx': 'ÉMISSION (TX)',
            'rx': 'RÉCEPTION (RX)',
            'boitier': 'BOÎTIER'
        }.get(module, module.upper())
        
        self.label_alerte_temp.setText(
            f"⚠️ ALERTE 70°C : {module_nom} = {temperature:.1f}°C\n"
            f"Surveillez la température !"
        )
        self.label_alerte_temp.setVisible(True)
        
        # Son alerte
        if self.audio_manager:
            self.audio_manager.bip_alerte_temperature()
    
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
                font-size: 16px;
                font-weight: bold;
                text-align: center;
                padding: 10px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #ff0000, stop:1 #cc0000);
                border: 3px solid #ff0000;
                border-radius: 5px;
            }}
        """)
        self.label_alerte_temp.setVisible(True)
        
        # Son critique
        if self.audio_manager:
            self.audio_manager.bip_critique_temperature()
    
    # ═══════════════════════════════════════════════════════════════════
    # GESTION AUDIO
    # ═══════════════════════════════════════════════════════════════════
    
    def on_volume_change(self, value):
        """Changement volume"""
        self.label_volume.setText(f"{value}%")
        if self.audio_manager:
            self.audio_manager.set_volume(value)
    
    def tester_son(self):
        """Test son"""
        if self.audio_manager:
            self.audio_manager.bip_succes()
    
    # ═══════════════════════════════════════════════════════════════════
    # GESTION LUMINOSITÉ
    # ═══════════════════════════════════════════════════════════════════
    
    def on_luminosite_change(self, value):
        """Changement luminosité"""
        self.label_luminosite.setText(f"{value}%")
        if self.luminosite_manager:
            self.luminosite_manager.set_luminosite(value)
