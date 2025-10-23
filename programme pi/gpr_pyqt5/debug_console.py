"""
Console de Debug Hardware - Monitoring en temps réel
Affiche tous les événements hardware pour les tests sur PC
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QTextEdit, QPushButton, 
                             QHBoxLayout, QLabel, QCheckBox)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal, QObject
from PyQt5.QtGui import QTextCursor, QFont
from datetime import datetime
import json

class HardwareMonitor(QObject):
    """
    Singleton pour capturer tous les événements hardware
    """
    # Signaux pour broadcaster les événements
    event_logged = pyqtSignal(str, str, dict)  # type, message, data
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.initialized = False
        return cls._instance
    
    def __init__(self):
        if self.initialized:
            return
        super().__init__()
        self.initialized = True
        self.enabled = True
    
    def log_gpio(self, pin, state, description=""):
        """Log événement GPIO"""
        if not self.enabled:
            return
        data = {
            'pin': pin,
            'state': state,
            'description': description
        }
        self.event_logged.emit('GPIO', f"Pin {pin} → {'HIGH' if state else 'LOW'} {description}", data)
    
    def log_i2c(self, device, register, value, operation="READ"):
        """Log événement I2C"""
        if not self.enabled:
            return
        data = {
            'device': device,
            'register': hex(register),
            'value': value,
            'operation': operation
        }
        self.event_logged.emit('I2C', f"{operation} {device} reg:{hex(register)} = {value}", data)
    
    def log_spi(self, device, data_sent, data_received=""):
        """Log événement SPI"""
        if not self.enabled:
            return
        data = {
            'device': device,
            'sent': data_sent,
            'received': data_received
        }
        self.event_logged.emit('SPI', f"{device} TX:{data_sent} RX:{data_received}", data)
    
    def log_hackrf(self, command, params):
        """Log commande HackRF"""
        if not self.enabled:
            return
        data = {
            'command': command,
            'params': params
        }
        self.event_logged.emit('HACKRF', f"{command} {params}", data)
    
    def log_encoder(self, position, delta):
        """Log encodeur roue"""
        if not self.enabled:
            return
        data = {
            'position': position,
            'delta': delta
        }
        self.event_logged.emit('ENCODER', f"Position: {position} (Δ{delta:+d})", data)
    
    def log_custom(self, category, message, data=None):
        """Log événement personnalisé"""
        if not self.enabled:
            return
        self.event_logged.emit(category, message, data or {})


class DebugConsole(QWidget):
    """
    Fenêtre de debug pour monitoring hardware
    """
    
    def __init__(self):
        super().__init__()
        self.monitor = HardwareMonitor()
        
        # ⭐ INITIALISER ATTRIBUTS AVANT init_ui
        self.auto_scroll = True
        self.filters = {
            'GPIO': True,
            'I2C': True,
            'SPI': True,
            'HACKRF': True,
            'ENCODER': True,
            'CUSTOM': True
        }
        self.event_count = 0
        
        # UI
        self.init_ui()
        
        # Connecter au monitor APRÈS init_ui
        self.monitor.event_logged.connect(self.on_event)
    
    def init_ui(self):
        """Interface console"""
        self.setWindowTitle("🔧 Hardware Monitor - Debug Console")
        self.setGeometry(850, 100, 600, 700)
        
        # Style
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: #00ff00;
                font-family: 'Consolas', 'Courier New', monospace;
            }
            QTextEdit {
                background-color: #0a0a0a;
                color: #00ff00;
                border: 2px solid #00ff00;
                border-radius: 5px;
                padding: 5px;
                font-size: 11px;
            }
            QPushButton {
                background-color: #2a2a2a;
                color: #00ff00;
                border: 2px solid #00ff00;
                border-radius: 5px;
                padding: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #00ff00;
                color: #000000;
            }
            QCheckBox {
                color: #00ff00;
                spacing: 5px;
            }
            QCheckBox::indicator {
                width: 15px;
                height: 15px;
                border: 2px solid #00ff00;
                border-radius: 3px;
                background-color: #0a0a0a;
            }
            QCheckBox::indicator:checked {
                background-color: #00ff00;
            }
        """)
        
        layout = QVBoxLayout()
        
        # === HEADER ===
        header = QHBoxLayout()
        
        title = QLabel("🔧 HARDWARE MONITOR")
        title.setStyleSheet("font-size: 16px; font-weight: bold; color: #00ff00;")
        header.addWidget(title)
        
        header.addStretch()
        
        # Compteur événements
        self.counter_label = QLabel("Événements: 0")
        self.counter_label.setStyleSheet("font-size: 12px; color: #ffff00;")
        header.addWidget(self.counter_label)
        self.event_count = 0
        
        layout.addLayout(header)
        
        # === FILTRES ===
        filters_layout = QHBoxLayout()
        
        for category in ['GPIO', 'I2C', 'SPI', 'HACKRF', 'ENCODER']:
            cb = QCheckBox(category)
            cb.setChecked(True)
            cb.stateChanged.connect(lambda state, cat=category: self.toggle_filter(cat, state))
            filters_layout.addWidget(cb)
        
        filters_layout.addStretch()
        
        layout.addLayout(filters_layout)
        
        # === CONSOLE TEXT ===
        self.console = QTextEdit()
        self.console.setReadOnly(True)
        self.console.setFont(QFont("Consolas", 10))
        layout.addWidget(self.console)
        
        # === CONTRÔLES ===
        controls = QHBoxLayout()
        
        btn_clear = QPushButton("🗑️ CLEAR")
        btn_clear.clicked.connect(self.clear_console)
        controls.addWidget(btn_clear)
        
        btn_save = QPushButton("💾 SAVE LOG")
        btn_save.clicked.connect(self.save_log)
        controls.addWidget(btn_save)
        
        self.cb_autoscroll = QCheckBox("Auto-scroll")
        self.cb_autoscroll.setChecked(True)
        self.cb_autoscroll.stateChanged.connect(lambda s: setattr(self, 'auto_scroll', bool(s)))
        controls.addWidget(self.cb_autoscroll)
        
        controls.addStretch()
        
        btn_test = QPushButton("🧪 TEST EVENTS")
        btn_test.clicked.connect(self.test_events)
        controls.addWidget(btn_test)
        
        layout.addLayout(controls)
        
        self.setLayout(layout)
        
        # Message bienvenue
        self.log_system("Console de debug hardware démarrée")
        self.log_system("Tous les événements hardware seront affichés ici")
    
    def toggle_filter(self, category, state):
        """Active/désactive filtre"""
        self.filters[category] = bool(state)
    
    def on_event(self, event_type, message, data):
        """Reçoit événement du monitor"""
        if not self.filters.get(event_type, True):
            return
        
        self.event_count += 1
        self.counter_label.setText(f"Événements: {self.event_count}")
        
        # Timestamp
        timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        
        # Couleur selon type
        colors = {
            'GPIO': '#00ffff',      # Cyan
            'I2C': '#ff00ff',       # Magenta
            'SPI': '#ffaa00',       # Orange
            'HACKRF': '#ff0066',    # Rose
            'ENCODER': '#00ff88',   # Vert
            'CUSTOM': '#ffffff',    # Blanc
            'SYSTEM': '#ffff00'     # Jaune
        }
        color = colors.get(event_type, '#00ff00')
        
        # Format message
        html = f'<span style="color: #888888;">[{timestamp}]</span> '
        html += f'<span style="color: {color}; font-weight: bold;">[{event_type:8s}]</span> '
        html += f'<span style="color: #00ff00;">{message}</span>'
        
        # Ajoute data en JSON si présent
        if data:
            json_str = json.dumps(data, indent=2)
            html += f'<br><span style="color: #666666; font-size: 9px;">{json_str}</span>'
        
        self.console.append(html)
        
        # Auto-scroll
        if self.auto_scroll:
            self.console.moveCursor(QTextCursor.End)
    
    def log_system(self, message):
        """Log message système"""
        self.on_event('SYSTEM', message, {})
    
    def clear_console(self):
        """Efface console"""
        self.console.clear()
        self.event_count = 0
        self.counter_label.setText("Événements: 0")
        self.log_system("Console effacée")
    
    def save_log(self):
        """Sauvegarde log"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"hardware_log_{timestamp}.txt"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(self.console.toPlainText())
            self.log_system(f"Log sauvegardé: {filename}")
        except Exception as e:
            self.log_system(f"Erreur sauvegarde: {e}")
    
    def test_events(self):
        """Génère événements de test"""
        self.log_system("Génération événements test...")
        
        # Test GPIO
        self.monitor.log_gpio(17, True, "LED TX ON")
        self.monitor.log_gpio(27, False, "LED RX OFF")
        
        # Test I2C
        self.monitor.log_i2c("BME280", 0xF7, [0x50, 0x23, 0x80], "READ")
        self.monitor.log_i2c("MPU6050", 0x3B, 0x00, "WRITE")
        
        # Test SPI
        self.monitor.log_spi("HACKRF", "0xFF 0x01 0x23", "0x00 0xAA 0x55")
        
        # Test HackRF
        self.monitor.log_hackrf("SET_FREQ", {"freq": 433920000, "channel": 0})
        self.monitor.log_hackrf("START_TX", {"sample_rate": 20000000})
        
        # Test Encoder
        self.monitor.log_encoder(1523, +5)
        self.monitor.log_encoder(1528, +5)
        
        self.log_system("Tests terminés")


# === USAGE DANS VOTRE CODE HARDWARE ===

# Exemple: hardware_manager.py
"""
from debug_console import HardwareMonitor

class HackRFControl:
    def __init__(self):
        self.monitor = HardwareMonitor()
    
    def set_frequency(self, freq):
        # Votre code hardware ici
        ...
        
        # Log pour debug
        self.monitor.log_hackrf("SET_FREQ", {"freq": freq})
    
    def start_tx(self):
        # Votre code hardware ici
        ...
        
        # Log pour debug
        self.monitor.log_hackrf("START_TX", {"power": self.tx_power})


class GPIOControl:
    def __init__(self):
        self.monitor = HardwareMonitor()
    
    def set_led(self, pin, state):
        # Votre code GPIO ici
        # GPIO.output(pin, state)
        
        # Log pour debug
        self.monitor.log_gpio(pin, state, f"LED {'ON' if state else 'OFF'}")
"""