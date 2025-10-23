"""
Page Scan 2D - Radargram temps réel AMÉLIORÉ
Code adapté de interface_simple.py (lignes 589-709)
Colormap 'hot' (rouge/noir/jaune/blanc) + profondeur réelle
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel)
from PyQt5.QtCore import Qt, QTimer
import matplotlib
matplotlib.use('Qt5Agg')
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure
import numpy as np
from ui.styles import *
import config

class PageScan2D(QWidget):
    """Page Scan 2D Cyberpunk avec radargram temps réel"""
    
    def __init__(self, parent_window):
        super().__init__()
        self.parent_window = parent_window
        self.scanning = False
        
        # Données B-scan
        self.bscan_matrice_2d = None
        self.bscan_nb_points_actuels = 0
        self.bscan_nb_points_total = 30
        self.bscan_profondeur_max_cm = 0
        self.bscan_distance_totale_cm = 150
        self.cavites_detectees = []
        
        self.init_ui()
        
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_scan)
    
    def init_ui(self):
        """Initialise interface"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(5, 5, 5, 5)
        
        # === HEADER ===
        header = QHBoxLayout()
        
        btn_retour = QPushButton("← RETOUR")
        btn_retour.setStyleSheet(BUTTON_SECONDARY_STYLE)
        btn_retour.setFixedSize(120, 40)
        btn_retour.clicked.connect(self.retour_menu)
        header.addWidget(btn_retour)
        
        header.addStretch()
        
        titre = QLabel("SCAN 2D")
        titre.setStyleSheet(LABEL_TITLE_STYLE)
        header.addWidget(titre)
        
        header.addStretch()
        
        main_layout.addLayout(header)
        
        # === PROGRESSION ===
        self.label_progression = QLabel("📊 Préparation...")
        self.label_progression.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_CYAN};
                font-size: 12px;
                font-weight: bold;
                padding: 8px;
                background: rgba(45,50,80,0.8);
                border: 2px solid {CYBER_CYAN};
                border-radius: 5px;
            }}
        """)
        main_layout.addWidget(self.label_progression)
        
        # === RADARGRAM TEMPS RÉEL ===
        self.canvas = RadargramCanvasAmeliore()
        main_layout.addWidget(self.canvas, stretch=10)
        
        # === RÉSULTATS ===
        self.label_resultats = QLabel("En attente de scan...")
        self.label_resultats.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_CYAN};
                font-size: 14px;
                font-weight: bold;
                padding: 10px;
                background: rgba(45,50,80,0.8);
                border: 2px solid {CYBER_CYAN};
                border-radius: 5px;
            }}
        """)
        self.label_resultats.setMinimumHeight(60)
        main_layout.addWidget(self.label_resultats)
        
        # === BOUTONS ===
        controls = QHBoxLayout()
        
        self.btn_demarrer = QPushButton("▶ DÉMARRER")
        self.btn_demarrer.setStyleSheet(BUTTON_START_STYLE)
        self.btn_demarrer.setMinimumHeight(50)
        self.btn_demarrer.clicked.connect(self.toggle_scan)
        controls.addWidget(self.btn_demarrer)
        
        self.btn_arreter = QPushButton("⏹ ARRÊTER")
        self.btn_arreter.setStyleSheet(BUTTON_STOP_STYLE)
        self.btn_arreter.setMinimumHeight(50)
        self.btn_arreter.setEnabled(False)
        self.btn_arreter.clicked.connect(self.toggle_scan)
        controls.addWidget(self.btn_arreter)
        
        main_layout.addLayout(controls)
        
        self.setLayout(main_layout)
    
    def toggle_scan(self):
        """Démarre/arrête"""
        if not self.scanning:
            self.demarrer_scan()
        else:
            self.arreter_scan()
    
    def demarrer_scan(self):
        """Démarre scan B-scan"""
        self.scanning = True
        self.btn_demarrer.setEnabled(False)
        self.btn_arreter.setEnabled(True)
        self.label_resultats.setText("⚡ SCAN 2D EN COURS...")
        
        # Initialise matrice
        nb_profondeurs = 200
        
        # ⭐ CALCUL PROFONDEUR RÉELLE depuis vitesse roche
        vitesse_roche = self.get_vitesse_roche()  # m/s
        temps_max = nb_profondeurs / 40000000  # Sample rate simulé
        profondeur_max_m = (temps_max * vitesse_roche) / 2  # aller-retour
        self.bscan_profondeur_max_cm = profondeur_max_m * 100  # en cm
        
        print(f"📊 B-scan 2D : profondeur max = {self.bscan_profondeur_max_cm:.0f} cm")
        
        self.bscan_matrice_2d = np.zeros((nb_profondeurs, self.bscan_nb_points_total))
        self.bscan_nb_points_actuels = 0
        self.cavites_detectees = []
        
        # Lance timer
        self.timer.start(150)  # 150ms entre points
    
    def update_scan(self):
        """Mise à jour point par point"""
        if self.bscan_nb_points_actuels >= self.bscan_nb_points_total:
            self.arreter_scan()
            return
        
        # Génère colonne
        colonne = self.generer_colonne_bscan(
            self.bscan_matrice_2d.shape[0], 
            self.bscan_nb_points_actuels, 
            self.bscan_nb_points_total
        )
        
        self.bscan_matrice_2d[:, self.bscan_nb_points_actuels] = colonne
        
        # Détecte cavités
        cavites = self.detecter_pics_colonne(colonne, self.bscan_nb_points_actuels)
        if len(cavites) > 0:
            self.cavites_detectees.extend(cavites)
        
        self.bscan_nb_points_actuels += 1
        
        # Update visualisation
        self.canvas.update_radargram(
            self.bscan_matrice_2d,
            self.bscan_nb_points_actuels,
            self.bscan_nb_points_total,
            self.bscan_profondeur_max_cm,
            self.bscan_distance_totale_cm
        )
        
        # Progression
        progress = int((self.bscan_nb_points_actuels / self.bscan_nb_points_total) * 100)
        self.label_progression.setText(
            f"📊 Progression : {progress}% ({self.bscan_nb_points_actuels}/{self.bscan_nb_points_total} points) | "
            f"Prof. max : {self.bscan_profondeur_max_cm:.0f} cm"
        )
        
        # Résultats intermédiaires
        if len(self.cavites_detectees) > 0:
            derniere = self.cavites_detectees[-1]
            self.label_resultats.setText(
                f"◉ CAVITÉ DÉTECTÉE !\n"
                f"Position: {derniere['position_cm']:.0f}cm | "
                f"Profondeur: {derniere['profondeur_cm']:.0f}cm | "
                f"Taille: ~{derniere['taille_cm']:.0f}cm"
            )
    
    def generer_colonne_bscan(self, nb_profondeurs, position, nb_total):
        """Génère une colonne de données B-scan simulées"""
        colonne = np.random.rand(nb_profondeurs) * 0.2
        
        # Nombre d'échos aléatoire
        nb_echos = np.random.randint(0, 4)
        
        for _ in range(nb_echos):
            prof_idx = np.random.randint(20, nb_profondeurs - 20)
            amplitude = 0.5 + np.random.rand() * 0.5
            largeur = np.random.randint(3, 10)
            
            for j in range(max(0, prof_idx - largeur), min(nb_profondeurs, prof_idx + largeur)):
                distance = abs(j - prof_idx)
                colonne[j] += amplitude * np.exp(-(distance**2) / (2 * (largeur/3)**2))
        
        colonne = np.clip(colonne, 0, 1)
        
        return colonne
    
    def detecter_pics_colonne(self, colonne, position_idx):
        """Détecte cavités dans une colonne"""
        cavites = []
        seuil = 0.6
        
        for i in range(5, len(colonne) - 5):
            if colonne[i] > seuil:
                if colonne[i] > colonne[i-1] and colonne[i] > colonne[i+1]:
                    # Profondeur réelle
                    profondeur_cm = (i / len(colonne)) * self.bscan_profondeur_max_cm
                    
                    # Position latérale (DROITE vers GAUCHE)
                    position_cm = self.bscan_distance_totale_cm - (position_idx / self.bscan_nb_points_total) * self.bscan_distance_totale_cm
                    
                    # Taille cavité
                    largeur = 0
                    for j in range(1, 10):
                        if i-j >= 0 and colonne[i-j] > seuil/2:
                            largeur += 1
                        if i+j < len(colonne) and colonne[i+j] > seuil/2:
                            largeur += 1
                    
                    taille_cm = (largeur / len(colonne)) * self.bscan_profondeur_max_cm * 0.5
                    taille_cm = max(3, min(25, taille_cm))
                    
                    cavites.append({
                        'position_cm': position_cm,
                        'profondeur_cm': profondeur_cm,
                        'taille_cm': taille_cm,
                        'amplitude': float(colonne[i])
                    })
        
        return cavites
    
    def arreter_scan(self):
        """Arrête scan"""
        self.scanning = False
        self.timer.stop()
        self.btn_demarrer.setEnabled(True)
        self.btn_arreter.setEnabled(False)
        
        # Résultats finaux
        if len(self.cavites_detectees) > 0:
            cavites_str = "\n".join([
                f"Cavité {i+1}: {c['taille_cm']:.0f}cm @ Prof.{c['profondeur_cm']:.0f}cm, Pos.{c['position_cm']:.0f}cm"
                for i, c in enumerate(self.cavites_detectees[:5])
            ])
            self.label_resultats.setText(
                f"✅ SCAN TERMINÉ - {len(self.cavites_detectees)} cavité(s)\n{cavites_str}"
            )
        else:
            self.label_resultats.setText("✅ SCAN TERMINÉ - Aucune cavité détectée")
    
    def get_vitesse_roche(self):
        """Retourne vitesse de la roche actuelle"""
        roche_info = config.ROCHES_DATABASE.get(config.ROCHE_ACTUELLE)
        if roche_info:
            return roche_info['vitesse']
        return 100000000  # Défaut
    
    def reset_scan(self):
        """Réinitialise"""
        self.scanning = False
        self.cavites_detectees = []
        self.bscan_nb_points_actuels = 0
        self.canvas.reset()
        self.label_progression.setText("📊 Préparation...")
        self.label_resultats.setText("En attente de scan...")
        self.btn_demarrer.setEnabled(True)
        self.btn_arreter.setEnabled(False)
    
    def retour_menu(self):
        if self.scanning:
            self.arreter_scan()
        self.parent_window.show_menu()


class RadargramCanvasAmeliore(FigureCanvasQTAgg):
    """Canvas radargram AMÉLIORÉ avec colormap 'hot'"""
    
    def __init__(self):
        self.fig = Figure(figsize=(8, 4), dpi=100, facecolor='#3d4363')
        self.ax = self.fig.add_subplot(111)
        super().__init__(self.fig)
        
        self.fig.tight_layout(pad=0.5)
        self.colorbar = None
        self.init_plot()
    
    def init_plot(self):
        """Initialise"""
        self.ax.set_facecolor('#4a5075')
        self.ax.set_xlabel("Position latérale (cm)", color=CYBER_CYAN, fontsize=10, fontweight='bold')
        self.ax.set_ylabel("Profondeur (cm)", color=CYBER_CYAN, fontsize=10, fontweight='bold')
        self.ax.set_title("📊 B-SCAN 2D TEMPS RÉEL", color=CYBER_PINK, fontsize=12, fontweight='bold')
        self.ax.tick_params(colors=CYBER_TEXT, labelsize=8)
        self.ax.spines['bottom'].set_color(CYBER_CYAN)
        self.ax.spines['left'].set_color(CYBER_CYAN)
        self.ax.spines['top'].set_visible(False)
        self.ax.spines['right'].set_visible(False)
        self.draw()
    
    def update_radargram(self, matrice, nb_points_actuels, nb_points_total, 
                        profondeur_max_cm, distance_totale_cm):
        """Mise à jour avec colormap 'hot' (rouge/noir/jaune/blanc)"""
        if matrice is None:
            return
        
        try:
            self.ax.clear()
            
            # Matrice partielle
            matrice_partielle = matrice[:, :nb_points_actuels]
            
            # ⭐ Extent avec profondeur RÉELLE
            extent_cm = [
                0,
                (nb_points_actuels / nb_points_total) * distance_totale_cm,
                profondeur_max_cm,
                0
            ]
            
            # ⭐ COLORMAP 'HOT' (rouge/noir/jaune/blanc typique GPR)
            im = self.ax.imshow(
                matrice_partielle,
                aspect='auto',
                cmap='hot',  # ⭐ COULEURS GPR
                interpolation='bilinear',
                extent=extent_cm
            )
            
            # Colorbar (une seule fois)
            if self.colorbar is None:
                self.colorbar = self.fig.colorbar(im, ax=self.ax)
                self.colorbar.set_label('Intensité', color=CYBER_TEXT)
                self.colorbar.ax.tick_params(colors=CYBER_TEXT)
            
            # Style
            self.ax.set_facecolor('#4a5075')
            self.ax.set_xlabel('Position latérale (cm)', 
                                     color=CYBER_CYAN, 
                                     fontweight='bold')
            self.ax.set_ylabel('Profondeur (cm)', 
                                     color=CYBER_CYAN, 
                                     fontweight='bold')
            self.ax.set_title('📊 B-SCAN 2D TEMPS RÉEL', 
                                   color=CYBER_PINK, 
                                   fontweight='bold', fontsize=12)
            
            self.ax.tick_params(colors=CYBER_TEXT, labelsize=8)
            self.ax.grid(True, alpha=0.2, color=CYBER_CYAN)
            
            # Redessine
            self.fig.tight_layout(pad=0.5)
            self.draw()
            
        except Exception as e:
            print(f"⚠️ Erreur update radargram : {e}")
    
    def reset(self):
        self.colorbar = None
        self.init_plot()