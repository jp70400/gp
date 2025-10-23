"""
Page Scan 3D - Acquisition multi-lignes guidée
AVEC RADARGRAM TEMPS RÉEL identique au scan 2D
VERSION COMPLÈTE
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

class PageScan3D(QWidget):
    """Page Scan 3D Cyberpunk avec radargram temps réel par ligne"""
    
    def __init__(self, parent_window):
        super().__init__()
        self.parent_window = parent_window
        self.scanning = False
        self.ligne_actuelle = 0
        self.distance_ligne1 = 0
        self.distance_parcourue = 0
        self.distance_max = 0
        self.scans_lignes = []
        
        # Données B-scan temps réel
        self.bscan_matrice_2d = None
        self.bscan_nb_points_actuels = 0
        self.bscan_nb_points_total = 30
        self.bscan_profondeur_max_cm = 0
        self.bscan_distance_totale_cm = 150
        self.cavites_ligne = []
        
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
        
        titre = QLabel("SCAN 3D")
        titre.setStyleSheet(LABEL_TITLE_STYLE)
        header.addWidget(titre)
        
        header.addStretch()
        
        main_layout.addLayout(header)
        
        # === STATUS ===
        self.label_status = QLabel("Prêt pour ligne 1")
        self.label_status.setStyleSheet(f"""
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
        main_layout.addWidget(self.label_status)
        
        # === RADARGRAM LIGNE EN COURS (identique scan 2D) ===
        self.canvas = RadargramCanvas3D()
        main_layout.addWidget(self.canvas, stretch=8)
        
        # === INSTRUCTIONS ===
        self.label_instructions = QLabel(
            "Instructions:\n"
            "• Position: Haut-droite du mur\n"
            "• Direction: Vers la gauche\n"
            "• Distance ligne 1: sera mémorisée"
        )
        self.label_instructions.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_TEXT};
                font-size: 12px;
                padding: 10px;
                background: rgba(45,50,80,0.6);
                border: 1px solid {CYBER_CYAN};
                border-radius: 5px;
            }}
        """)
        main_layout.addWidget(self.label_instructions)
        
        # === PROGRESSION LIGNES ===
        self.layout_lignes = QHBoxLayout()
        self.btns_lignes = []
        for i in range(config.SCAN_3D_NB_LIGNES):
            btn = QPushButton(f"L{i+1}")
            btn.setStyleSheet(BUTTON_UNSELECTED_STYLE)
            btn.setFixedSize(60, 40)
            btn.setEnabled(False)
            self.btns_lignes.append(btn)
            self.layout_lignes.addWidget(btn)
        
        self.layout_lignes.addStretch()
        main_layout.addLayout(self.layout_lignes)
        
        # === BOUTONS CONTRÔLE ===
        controls = QHBoxLayout()
        
        self.btn_ligne = QPushButton("▶ LIGNE SUIVANTE")
        self.btn_ligne.setStyleSheet(BUTTON_START_STYLE)
        self.btn_ligne.setMinimumHeight(50)
        self.btn_ligne.clicked.connect(self.demarrer_ligne)
        controls.addWidget(self.btn_ligne)
        
        self.btn_stop = QPushButton("⏹ STOP")
        self.btn_stop.setStyleSheet(BUTTON_STOP_STYLE)
        self.btn_stop.setMinimumHeight(50)
        self.btn_stop.setEnabled(False)
        self.btn_stop.clicked.connect(self.arreter_ligne)
        controls.addWidget(self.btn_stop)
        
        main_layout.addLayout(controls)
        
        # === BOUTON COMPILATION (caché au début) ===
        self.btn_compilation = QPushButton("🔄 COMPILATION 3D")
        self.btn_compilation.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 {CYBER_PURPLE},
                    stop:1 {CYBER_PINK}
                );
                color: {CYBER_TEXT};
                border: 2px solid {CYBER_PURPLE};
                border-radius: 8px;
                padding: 15px;
                font-size: 18px;
                font-weight: bold;
                box-shadow: 0 0 20px rgba(181,55,242,0.8);
            }}
            QPushButton:hover {{
                box-shadow: 0 0 30px rgba(181,55,242,1.0);
            }}
        """)
        self.btn_compilation.setMinimumHeight(60)
        self.btn_compilation.clicked.connect(self.compiler_3d)
        self.btn_compilation.setVisible(False)
        main_layout.addWidget(self.btn_compilation)
        
        self.setLayout(main_layout)
        
        self.update_ligne_buttons()
    
    def demarrer_ligne(self):
        """Démarre acquisition ligne avec radargram temps réel"""
        self.scanning = True
        self.cavites_ligne = []
        
        # Initialise matrice B-scan
        nb_profondeurs = 200
        
        # Calcul profondeur réelle
        vitesse_roche = self.get_vitesse_roche()
        temps_max = nb_profondeurs / 40000000
        profondeur_max_m = (temps_max * vitesse_roche) / 2
        self.bscan_profondeur_max_cm = profondeur_max_m * 100
        
        self.bscan_matrice_2d = np.zeros((nb_profondeurs, self.bscan_nb_points_total))
        self.bscan_nb_points_actuels = 0
        
        self.btn_ligne.setEnabled(False)
        self.btn_stop.setEnabled(True)
        self.label_status.setText(f"⚡ SCAN LIGNE {self.ligne_actuelle + 1} EN COURS...")
        self.timer.start(150)
    
    def arreter_ligne(self):
        """Arrête ligne"""
        self.scanning = False
        self.timer.stop()
        
        # Mémoriser distance ligne 1
        if self.ligne_actuelle == 0:
            self.distance_ligne1 = self.bscan_distance_totale_cm
            self.label_instructions.setText(
                f"Instructions:\n"
                f"• Distance ligne 1: {self.distance_ligne1:.0f}cm (mémorisée)\n"
                f"• Descendre de {config.SCAN_3D_ESPACEMENT_CM}cm\n"
                f"• Position: Haut-droite aligné"
            )
        
        # Sauvegarder scan ligne
        vitesse_roche = self.get_vitesse_roche()
        ligne_data = {
            'mode': 'B-SCAN',
            'ligne': self.ligne_actuelle + 1,
            'nb_points': self.bscan_nb_points_total,
            'distance_totale': self.bscan_distance_totale_cm / 100,
            'nb_cavites': len(self.cavites_ligne),
            'cavites': self.cavites_ligne,
            'profondeur_max_cm': self.bscan_profondeur_max_cm,
            'vitesse_roche': vitesse_roche
        }
        self.scans_lignes.append(ligne_data)
        
        # Ligne suivante
        self.ligne_actuelle += 1
        self.update_ligne_buttons()
        
        if self.ligne_actuelle < config.SCAN_3D_NB_LIGNES:
            self.label_status.setText(f"✓ Ligne {self.ligne_actuelle} terminée. Prêt pour ligne {self.ligne_actuelle + 1}")
            self.btn_ligne.setEnabled(True)
            self.btn_stop.setEnabled(False)
            self.canvas.reset()
        else:
            # Toutes lignes terminées
            self.label_status.setText(f"✓ TOUTES LES LIGNES TERMINÉES\n📏 {len(self.scans_lignes)} lignes acquises")
            self.btn_ligne.setVisible(False)
            self.btn_stop.setVisible(False)
            self.btn_compilation.setVisible(True)
    
    def update_scan(self):
        """Mise à jour scan ligne (identique scan 2D)"""
        if self.bscan_nb_points_actuels >= self.bscan_nb_points_total:
            self.arreter_ligne()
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
            self.cavites_ligne.extend(cavites)
        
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
        
        if self.ligne_actuelle == 0:
            self.label_status.setText(
                f"⚡ Ligne 1 | {progress}% ({self.bscan_nb_points_actuels}/{self.bscan_nb_points_total})"
            )
        else:
            self.label_status.setText(
                f"⚡ Ligne {self.ligne_actuelle + 1}/{config.SCAN_3D_NB_LIGNES} | {progress}%"
            )
    
    def generer_colonne_bscan(self, nb_profondeurs, position, nb_total):
        """Génère colonne (identique scan 2D)"""
        colonne = np.random.rand(nb_profondeurs) * 0.2
        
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
        """Détecte cavités"""
        cavites = []
        seuil = 0.6
        
        for i in range(5, len(colonne) - 5):
            if colonne[i] > seuil:
                if colonne[i] > colonne[i-1] and colonne[i] > colonne[i+1]:
                    profondeur_cm = (i / len(colonne)) * self.bscan_profondeur_max_cm
                    position_cm = self.bscan_distance_totale_cm - (position_idx / self.bscan_nb_points_total) * self.bscan_distance_totale_cm
                    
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
                        'amplitude': float(colonne[i]),
                        'largeur_pixels': largeur
                    })
        
        return cavites
    
    def get_vitesse_roche(self):
        """Vitesse roche"""
        roche_info = config.ROCHES_DATABASE.get(config.ROCHE_ACTUELLE)
        if roche_info:
            return roche_info['vitesse']
        return 100000000
    
    def update_ligne_buttons(self):
        """Mise à jour boutons lignes"""
        for i, btn in enumerate(self.btns_lignes):
            if i < self.ligne_actuelle:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        background: #00ff88;
                        color: {CYBER_BG};
                        border: 2px solid #00ff88;
                        border-radius: 5px;
                        font-weight: bold;
                    }}
                """)
                btn.setText("✓")
            elif i == self.ligne_actuelle:
                btn.setStyleSheet(BUTTON_SELECTED_STYLE)
            else:
                btn.setStyleSheet(BUTTON_UNSELECTED_STYLE)
    
    def compiler_3d(self):
        """Lance compilation 3D"""
        self.parent_window.show_scan_3d_visualisation()
    
    def reset_scan(self):
        """Réinitialise"""
        self.scanning = False
        self.ligne_actuelle = 0
        self.distance_ligne1 = 0
        self.scans_lignes = []
        self.canvas.reset()
        self.label_status.setText("Prêt pour ligne 1")
        self.btn_ligne.setVisible(True)
        self.btn_ligne.setEnabled(True)
        self.btn_stop.setVisible(True)
        self.btn_stop.setEnabled(False)
        self.btn_compilation.setVisible(False)
        self.update_ligne_buttons()
    
    def retour_menu(self):
        if self.scanning:
            self.arreter_ligne()
        self.parent_window.show_menu()


class RadargramCanvas3D(FigureCanvasQTAgg):
    """Canvas radargram pour ligne 3D (identique scan 2D)"""
    
    def __init__(self):
        self.fig = Figure(figsize=(8, 3), dpi=100, facecolor='#2d3250')
        self.ax = self.fig.add_subplot(111)
        super().__init__(self.fig)
        self.fig.tight_layout(pad=0.5)
        self.colorbar = None
        self.init_plot()
    
    def init_plot(self):
        self.ax.set_facecolor('#363c5c')
        self.ax.set_xlabel("Position (cm)", color=CYBER_CYAN, fontsize=9)
        self.ax.set_ylabel("Prof. (cm)", color=CYBER_CYAN, fontsize=9)
        self.ax.set_title("LIGNE EN COURS", color=CYBER_PINK, fontsize=11, fontweight='bold')
        self.ax.tick_params(colors=CYBER_TEXT, labelsize=7)
        for spine in self.ax.spines.values():
            spine.set_color(CYBER_CYAN)
        self.draw()
    
    def update_radargram(self, matrice, nb_points_actuels, nb_points_total,
                        profondeur_max_cm, distance_totale_cm):
        """Mise à jour avec colormap 'hot'"""
        if matrice is None:
            return
        
        try:
            self.ax.clear()
            
            matrice_partielle = matrice[:, :nb_points_actuels]
            
            extent_cm = [
                0,
                (nb_points_actuels / nb_points_total) * distance_totale_cm,
                profondeur_max_cm,
                0
            ]
            
            # ⭐ COLORMAP 'HOT'
            im = self.ax.imshow(
                matrice_partielle,
                aspect='auto',
                cmap='hot',
                interpolation='bilinear',
                extent=extent_cm
            )
            
            # ⭐ PAS DE COLORBAR EN SCAN 3D (évite accumulation)
            
            self.ax.set_facecolor('#363c5c')
            self.ax.set_xlabel('Position (cm)', color=CYBER_CYAN, fontweight='bold', fontsize=9)
            self.ax.set_ylabel('Profondeur (cm)', color=CYBER_CYAN, fontweight='bold', fontsize=9)
            self.ax.set_title('LIGNE EN COURS', color=CYBER_PINK, fontweight='bold', fontsize=11)
            
            self.ax.tick_params(colors=CYBER_TEXT, labelsize=7)
            self.ax.grid(True, alpha=0.2, color=CYBER_CYAN)
            
            for spine in self.ax.spines.values():
                spine.set_color(CYBER_CYAN)
            
            self.fig.tight_layout(pad=0.5)
            self.draw()
            
        except Exception as e:
            print(f"⚠️ Erreur update radargram 3D : {e}")
    
    def reset(self):
        self.colorbar = None
        self.init_plot()