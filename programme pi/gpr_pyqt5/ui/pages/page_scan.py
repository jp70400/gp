"""
Page Scan - Visualisation en direct des scans GPR
A-scan / B-scan (radargram) / C-scan (3D)
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QButtonGroup, QRadioButton, QGroupBox)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont
import matplotlib
matplotlib.use('Qt5Agg')
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

class PageScan(QWidget):
    """Page de scan avec visualisation temps réel"""
    
    def __init__(self, parent_window):
        super().__init__()
        self.parent_window = parent_window
        self.scan_en_cours = False
        self.mode_scan = "A-scan"
        
        self.init_ui()
        
        # Timer pour simulation acquisition temps réel
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_scan)
        
    def init_ui(self):
        """Initialise l'interface"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(5, 5, 5, 5)
        main_layout.setSpacing(5)
        
        # === HEADER avec bouton retour EN HAUT À GAUCHE ===
        header = QHBoxLayout()
        
        btn_retour = QPushButton("← Menu")
        btn_retour.setMaximumWidth(120)
        btn_retour.setMinimumHeight(40)
        btn_retour.setStyleSheet("""
            QPushButton {
                background-color: #757575;
                color: white;
                font-size: 14px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #616161;
            }
        """)
        btn_retour.clicked.connect(self.retour_menu)
        header.addWidget(btn_retour)
        
        header.addStretch()
        
        titre = QLabel("📡 SCAN EN COURS")
        titre.setFont(QFont("Arial", 16, QFont.Bold))
        header.addWidget(titre)
        
        header.addStretch()
        
        main_layout.addLayout(header)
        
        # === CONTRÔLES MODE SCAN ===
        controls = QHBoxLayout()
        
        # Groupe radio pour mode scan
        group_mode = QGroupBox("Mode de scan")
        layout_mode = QHBoxLayout()
        
        self.btn_group = QButtonGroup()
        
        self.radio_ascan = QRadioButton("A-scan")
        self.radio_ascan.setChecked(True)
        self.radio_ascan.toggled.connect(lambda: self.change_mode("A-scan"))
        self.btn_group.addButton(self.radio_ascan)
        layout_mode.addWidget(self.radio_ascan)
        
        self.radio_bscan = QRadioButton("B-scan (Radargram)")
        self.radio_bscan.toggled.connect(lambda: self.change_mode("B-scan"))
        self.btn_group.addButton(self.radio_bscan)
        layout_mode.addWidget(self.radio_bscan)
        
        self.radio_cscan = QRadioButton("C-scan (3D)")
        self.radio_cscan.toggled.connect(lambda: self.change_mode("C-scan"))
        self.btn_group.addButton(self.radio_cscan)
        layout_mode.addWidget(self.radio_cscan)
        
        group_mode.setLayout(layout_mode)
        controls.addWidget(group_mode)
        
        controls.addStretch()
        
        # Bouton Start/Stop
        self.btn_start_stop = QPushButton("▶ DÉMARRER")
        self.btn_start_stop.setMinimumSize(150, 50)
        self.btn_start_stop.setStyleSheet("""
            QPushButton {
                background-color: #2e7d32;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #1b5e20;
            }
        """)
        self.btn_start_stop.clicked.connect(self.toggle_scan)
        controls.addWidget(self.btn_start_stop)
        
        main_layout.addLayout(controls)
        
        # === ZONE GRAPHIQUE (MAXIMUM D'ESPACE) ===
        self.canvas = MplCanvas(self, mode=self.mode_scan)
        main_layout.addWidget(self.canvas, stretch=10)
        
        # === STATUS BAR COMPACT ===
        status = QHBoxLayout()
        self.label_status = QLabel("En attente...")
        self.label_status.setStyleSheet("color: #757575; font-size: 11px;")
        status.addWidget(self.label_status)
        status.addStretch()
        
        self.label_profondeur = QLabel("Profondeur: - cm")
        self.label_profondeur.setStyleSheet("font-size: 11px;")
        status.addWidget(self.label_profondeur)
        
        main_layout.addLayout(status)
        
        self.setLayout(main_layout)
    
    def change_mode(self, mode):
        """Change le mode de scan"""
        if self.scan_en_cours:
            self.toggle_scan()
        
        self.mode_scan = mode
        self.canvas.set_mode(mode)
        self.label_status.setText(f"Mode: {mode}")
    
    def toggle_scan(self):
        """Démarre ou arrête le scan"""
        if not self.scan_en_cours:
            self.scan_en_cours = True
            self.btn_start_stop.setText("⏸ ARRÊTER")
            self.btn_start_stop.setStyleSheet("""
                QPushButton {
                    background-color: #c62828;
                    color: white;
                    font-size: 14px;
                    font-weight: bold;
                    border-radius: 5px;
                }
                QPushButton:hover {
                    background-color: #b71c1c;
                }
            """)
            self.label_status.setText(f"Scan {self.mode_scan} en cours...")
            self.timer.start(100)
        else:
            self.scan_en_cours = False
            self.btn_start_stop.setText("▶ DÉMARRER")
            self.btn_start_stop.setStyleSheet("""
                QPushButton {
                    background-color: #2e7d32;
                    color: white;
                    font-size: 14px;
                    font-weight: bold;
                    border-radius: 5px;
                }
                QPushButton:hover {
                    background-color: #1b5e20;
                }
            """)
            self.label_status.setText("Scan arrêté")
            self.timer.stop()
    
    def update_scan(self):
        """Met à jour le graphique"""
        self.canvas.update_plot()
        prof = np.random.randint(10, 50)
        self.label_profondeur.setText(f"Profondeur: {prof} cm")
    
    def retour_menu(self):
        """Retour au menu"""
        if self.scan_en_cours:
            self.toggle_scan()
        self.parent_window.show_page_principal()
    
    def show_ascan(self):
        """Affiche A-scan par défaut"""
        self.radio_ascan.setChecked(True)


class MplCanvas(FigureCanvasQTAgg):
    """Canvas matplotlib pour affichage graphiques GPR"""
    
    def __init__(self, parent=None, mode="A-scan"):
        self.fig = Figure(figsize=(10, 6), dpi=100)
        self.mode = mode
        self.is_3d = False
        
        if mode == "C-scan":
            self.ax = self.fig.add_subplot(111, projection='3d')
            self.is_3d = True
        else:
            self.ax = self.fig.add_subplot(111)
        
        super().__init__(self.fig)
        
        self.fig.tight_layout(pad=1)
        self.data_buffer = []
        self.init_plot()
    
    def set_mode(self, mode):
        """Change le mode d'affichage"""
        self.mode = mode
        self.fig.clear()
        
        if mode == "C-scan":
            self.ax = self.fig.add_subplot(111, projection='3d')
            self.is_3d = True
        else:
            self.ax = self.fig.add_subplot(111)
            self.is_3d = False
        
        self.data_buffer = []
        self.init_plot()
    
    def init_plot(self):
        """Initialise le graphique selon le mode"""
        if self.mode == "A-scan":
            self.ax.set_xlabel("Temps (ns)", fontsize=11, fontweight='bold')
            self.ax.set_ylabel("Amplitude", fontsize=11, fontweight='bold')
            self.ax.set_title("A-scan - Signal réfléchi", fontsize=13, fontweight='bold')
            self.ax.grid(True, alpha=0.3, linestyle='--')
            self.ax.set_xlim(0, 100)
            self.ax.set_ylim(-1, 1)
            
        elif self.mode == "B-scan":
            self.ax.set_xlabel("Distance (m)", fontsize=11, fontweight='bold')
            self.ax.set_ylabel("Temps (ns) / Profondeur", fontsize=11, fontweight='bold')
            self.ax.set_title("B-scan - Radargram (coupe verticale)", fontsize=13, fontweight='bold')
            
        elif self.mode == "C-scan":
            self.ax.set_xlabel("X (m)", fontsize=11, fontweight='bold')
            self.ax.set_ylabel("Y (m)", fontsize=11, fontweight='bold')
            self.ax.set_zlabel("Profondeur (cm)", fontsize=11, fontweight='bold')
            self.ax.set_title("C-scan - Visualisation 3D", fontsize=13, fontweight='bold')
        
        self.draw()
    
    def update_plot(self):
        """Met à jour avec données simulées GPR réalistes"""
        self.ax.clear()
        
        if self.mode == "A-scan":
            # A-scan: signal temporel réaliste GPR
            t = np.linspace(0, 100, 1000)
            
            # Signal de base avec decay exponentiel
            signal = np.exp(-t/30) * np.sin(2 * np.pi * 0.5 * t)
            
            # Ajouter bruit
            signal += np.random.randn(1000) * 0.05
            
            # Ajouter réflexions (cavités)
            # Réflexion 1 à ~20ns
            signal[200:230] += 0.4 * np.exp(-(t[200:230]-20)**2/10)
            # Réflexion 2 à ~60ns
            signal[600:640] += 0.25 * np.exp(-(t[600:640]-60)**2/15)
            
            self.ax.plot(t, signal, 'b-', linewidth=1.2, label='Signal réfléchi')
            self.ax.axhline(y=0, color='k', linestyle='--', alpha=0.3)
            
            # Marquer les réflexions
            self.ax.plot(20, signal[200], 'ro', markersize=8, label='Cavité détectée')
            self.ax.plot(60, signal[600], 'ro', markersize=8)
            
            self.ax.set_xlabel("Temps (ns)", fontsize=11, fontweight='bold')
            self.ax.set_ylabel("Amplitude", fontsize=11, fontweight='bold')
            self.ax.set_title("A-scan - Signal réfléchi", fontsize=13, fontweight='bold')
            self.ax.grid(True, alpha=0.3, linestyle='--')
            self.ax.set_xlim(0, 100)
            self.ax.set_ylim(-0.6, 0.8)
            self.ax.legend(loc='upper right', fontsize=9)
            
        elif self.mode == "B-scan":
            # B-scan: VRAI radargram GPR
            distance = np.linspace(0, 5, 200)  # 5 mètres
            temps = np.linspace(0, 100, 300)   # 100 ns
            
            # Créer radargram de base
            D, T = np.meshgrid(distance, temps)
            
            # Signal de fond (atténuation)
            radargram = -np.exp(-T/40) * (0.1 + 0.05*np.random.randn(300, 200))
            
            # Ajouter réflexion de surface
            radargram[0:5, :] += 0.8
            
            # Ajouter hyperboles (cavités typiques GPR)
            # Cavité 1 à 1.5m, 25ns
            for i, d in enumerate(distance):
                t_echo = 25 + 15*np.sqrt((d-1.5)**2 + 0.01)
                idx = int(t_echo * 3)
                if 0 <= idx < 300:
                    radargram[idx-2:idx+3, i] += 0.6 * np.exp(-((d-1.5)**2)/0.1)
            
            # Cavité 2 à 3.2m, 45ns
            for i, d in enumerate(distance):
                t_echo = 45 + 20*np.sqrt((d-3.2)**2 + 0.01)
                idx = int(t_echo * 3)
                if 0 <= idx < 300:
                    radargram[idx-2:idx+3, i] += 0.4 * np.exp(-((d-3.2)**2)/0.08)
            
            # Afficher avec colormap GPR typique
            im = self.ax.imshow(radargram, aspect='auto', cmap='seismic',
                               extent=[0, 5, 100, 0], vmin=-0.5, vmax=0.8,
                               interpolation='bilinear')
            
            self.ax.set_xlabel("Distance (m)", fontsize=11, fontweight='bold')
            self.ax.set_ylabel("Temps (ns) / Profondeur", fontsize=11, fontweight='bold')
            self.ax.set_title("B-scan - Radargram (coupe verticale)", fontsize=13, fontweight='bold')
            
            # Ajouter échelle profondeur à droite
            ax2 = self.ax.twinx()
            ax2.set_ylim(100, 0)
            ax2.set_ylabel('Profondeur estimée (cm)', fontsize=10)
            # Conversion temps -> profondeur (v≈0.1m/ns dans sol)
            prof_labels = [0, 10, 20, 30, 40, 50]
            ax2.set_yticks([p*2 for p in prof_labels])
            ax2.set_yticklabels(prof_labels)
            
            self.fig.colorbar(im, ax=self.ax, label='Amplitude', shrink=0.8, pad=0.1)
            
        elif self.mode == "C-scan":
            # C-scan: Visualisation 3D avec surfaces
            x = np.linspace(0, 5, 40)
            y = np.linspace(0, 4, 32)
            X, Y = np.meshgrid(x, y)
            
            # Surface du sol
            Z_surface = np.zeros_like(X)
            
            # Créer amplitude à profondeur donnée (25cm)
            amplitude = -0.3 + 0.1 * np.random.randn(32, 40)
            
            # Ajouter anomalies (cavités)
            # Cavité 1
            mask1 = ((X-1.5)**2 + (Y-2)**2) < 0.3
            amplitude[mask1] = 0.6
            Z1 = -25 * np.ones_like(X)
            Z1[~mask1] = np.nan
            
            # Cavité 2
            mask2 = ((X-3.5)**2 + (Y-1.5)**2) < 0.2
            amplitude[mask2] = 0.4
            Z2 = -35 * np.ones_like(X)
            Z2[~mask2] = np.nan
            
            # Cavité 3
            mask3 = ((X-2.8)**2 + (Y-3)**2) < 0.25
            amplitude[mask3] = 0.5
            Z3 = -20 * np.ones_like(X)
            Z3[~mask3] = np.nan
            
            # Afficher surface du sol
            self.ax.plot_surface(X, Y, Z_surface, alpha=0.3, color='brown', label='Surface')
            
            # Afficher cavités en 3D
            self.ax.plot_surface(X, Y, Z1, facecolors=plt.cm.Reds(amplitude),
                                alpha=0.8, shade=True)
            self.ax.plot_surface(X, Y, Z2, facecolors=plt.cm.Reds(amplitude),
                                alpha=0.8, shade=True)
            self.ax.plot_surface(X, Y, Z3, facecolors=plt.cm.Reds(amplitude),
                                alpha=0.8, shade=True)
            
            self.ax.set_xlabel("X (m)", fontsize=11, fontweight='bold')
            self.ax.set_ylabel("Y (m)", fontsize=11, fontweight='bold')
            self.ax.set_zlabel("Profondeur (cm)", fontsize=11, fontweight='bold')
            self.ax.set_title("C-scan - Visualisation 3D des cavités", fontsize=13, fontweight='bold')
            self.ax.set_zlim(-50, 5)
            
            # Vue isométrique
            self.ax.view_init(elev=25, azim=45)
        
        self.fig.tight_layout(pad=1)
        self.draw()


# Import pour colormap
import matplotlib.pyplot as plt