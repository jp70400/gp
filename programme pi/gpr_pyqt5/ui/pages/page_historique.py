"""
Page Historique - Liste scans sauvegardés
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QListWidget, QListWidgetItem, QTextEdit,
                             QSplitter, QMessageBox)
from PyQt5.QtCore import Qt
from ui.styles import *
import json
from datetime import datetime

class PageHistorique(QWidget):
    """Page Historique Cyberpunk"""
    
    def __init__(self, parent_window):
        super().__init__()
        self.parent_window = parent_window
        self.scans_data = []
        self.init_ui()
    
    def init_ui(self):
        """Initialise interface"""
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(10, 10, 10, 10)
        
        # === HEADER ===
        header = QHBoxLayout()
        
        btn_retour = QPushButton("← RETOUR")
        btn_retour.setStyleSheet(BUTTON_SECONDARY_STYLE)
        btn_retour.setFixedSize(120, 40)
        btn_retour.clicked.connect(self.parent_window.show_menu)
        header.addWidget(btn_retour)
        
        header.addStretch()
        
        titre = QLabel("HISTORIQUE")
        titre.setStyleSheet(LABEL_TITLE_STYLE)
        header.addWidget(titre)
        
        header.addStretch()
        
        main_layout.addLayout(header)
        
        # === SPLITTER liste + détails ===
        splitter = QSplitter(Qt.Horizontal)
        
        # === LISTE SCANS ===
        liste_widget = QWidget()
        liste_layout = QVBoxLayout()
        liste_layout.setContentsMargins(0, 0, 0, 0)
        
        label_liste = QLabel("Scans enregistrés:")
        label_liste.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_CYAN};
                font-size: 14px;
                font-weight: bold;
            }}
        """)
        liste_layout.addWidget(label_liste)
        
        self.list_scans = QListWidget()
        self.list_scans.setStyleSheet(f"""
            QListWidget {{
                background: {CYBER_PANEL};
                color: {CYBER_TEXT};
                border: 2px solid {CYBER_CYAN};
                border-radius: 5px;
                padding: 5px;
                font-size: 12px;
            }}
            QListWidget::item {{
                padding: 8px;
                border-bottom: 1px solid rgba(0,245,255,0.2);
            }}
            QListWidget::item:selected {{
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 {CYBER_PINK},
                    stop:1 {CYBER_PURPLE}
                );
                color: {CYBER_TEXT};
            }}
            QListWidget::item:hover {{
                background: rgba(0,245,255,0.1);
            }}
        """)
        self.list_scans.itemClicked.connect(self.afficher_details)
        liste_layout.addWidget(self.list_scans)
        
        # Boutons actions
        btn_layout = QHBoxLayout()
        
        btn_actualiser = QPushButton("🔄 Actualiser")
        btn_actualiser.setStyleSheet(BUTTON_SECONDARY_STYLE)
        btn_actualiser.clicked.connect(self.charger_historique)
        btn_layout.addWidget(btn_actualiser)
        
        btn_supprimer = QPushButton("🗑 Supprimer")
        btn_supprimer.setStyleSheet(f"""
            QPushButton {{
                background: {CYBER_PANEL};
                color: #ff3366;
                border: 2px solid #ff3366;
                border-radius: 5px;
                padding: 8px 15px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background: #ff3366;
                color: {CYBER_TEXT};
                box-shadow: 0 0 15px rgba(255,51,102,0.6);
            }}
        """)
        btn_supprimer.clicked.connect(self.supprimer_scan)
        btn_layout.addWidget(btn_supprimer)
        
        liste_layout.addLayout(btn_layout)
        
        liste_widget.setLayout(liste_layout)
        splitter.addWidget(liste_widget)
        
        # === PANNEAU DÉTAILS ===
        details_widget = QWidget()
        details_layout = QVBoxLayout()
        details_layout.setContentsMargins(0, 0, 0, 0)
        
        label_details = QLabel("Détails du scan:")
        label_details.setStyleSheet(f"""
            QLabel {{
                color: {CYBER_CYAN};
                font-size: 14px;
                font-weight: bold;
            }}
        """)
        details_layout.addWidget(label_details)
        
        self.text_details = QTextEdit()
        self.text_details.setReadOnly(True)
        self.text_details.setStyleSheet(f"""
            QTextEdit {{
                background: {CYBER_PANEL};
                color: {CYBER_TEXT};
                border: 2px solid {CYBER_CYAN};
                border-radius: 5px;
                padding: 10px;
                font-family: monospace;
                font-size: 11px;
            }}
        """)
        details_layout.addWidget(self.text_details)
        
        details_widget.setLayout(details_layout)
        splitter.addWidget(details_widget)
        
        # Répartition 40/60
        splitter.setStretchFactor(0, 40)
        splitter.setStretchFactor(1, 60)
        
        main_layout.addWidget(splitter)
        
        self.setLayout(main_layout)
    
    def charger_historique(self):
        """Charge scans depuis JSON"""
        self.list_scans.clear()
        self.text_details.clear()
        
        try:
            with open('data/scans_database.json', 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.scans_data = data.get('scans', [])
            
            # Trier par date
            self.scans_data.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
            
            # Ajouter à la liste
            for scan in self.scans_data:
                dt = datetime.fromisoformat(scan.get('timestamp', '2025-01-01T00:00:00'))
                date_str = dt.strftime("%d/%m/%Y %H:%M")
                
                scan_type = scan.get('type', 'Unknown')
                nb_cavites = len(scan.get('cavites', []))
                
                item_text = f"[{scan_type}] {date_str}"
                if nb_cavites > 0:
                    item_text += f" ({nb_cavites} cavité{'s' if nb_cavites > 1 else ''})"
                
                item = QListWidgetItem(item_text)
                item.setData(Qt.UserRole, scan)
                self.list_scans.addItem(item)
            
            if not self.scans_data:
                self.text_details.setText("Aucun scan enregistré.")
            else:
                self.text_details.setText(
                    f"═══════════════════════════════\n"
                    f"  {len(self.scans_data)} SCAN(S) CHARGÉ(S)\n"
                    f"═══════════════════════════════\n\n"
                    f"Sélectionnez un scan pour voir\n"
                    f"les détails complets.\n\n"
                    f"Style: CYBERPUNK SCI-FI"
                )
                
        except FileNotFoundError:
            self.text_details.setText(
                "═══════════════════════════════\n"
                "  AUCUN HISTORIQUE TROUVÉ\n"
                "═══════════════════════════════\n\n"
                "Le fichier 'data/scans_database.json'\n"
                "n'existe pas.\n\n"
                "Les scans seront automatiquement\n"
                "sauvegardés après vos premières\n"
                "acquisitions."
            )
        except json.JSONDecodeError:
            self.text_details.setText("❌ ERREUR: Fichier JSON corrompu")
        except Exception as e:
            self.text_details.setText(f"❌ ERREUR:\n{str(e)}")
    
    def afficher_details(self, item):
        """Affiche détails scan sélectionné"""
        scan = item.data(Qt.UserRole)
        
        details = []
        details.append("═" * 50)
        details.append(f"  SCAN ID: {scan.get('id', 'N/A')}")
        details.append("═" * 50)
        details.append(f"Type: {scan.get('type', 'Unknown')}")
        details.append(f"Mode: {scan.get('mode', 'Unknown')}")
        details.append("-" * 50)
        
        dt = datetime.fromisoformat(scan.get('timestamp', '2025-01-01T00:00:00'))
        details.append(f"Date: {dt.strftime('%d/%m/%Y à %H:%M:%S')}")
        details.append(f"Durée: {scan.get('duree_secondes', 0)}s")
        details.append("")
        
        details.append("PARAMÈTRES:")
        details.append(f"  • Fréquence: {scan.get('frequence_mhz', 0)} MHz")
        details.append(f"  • Puissance: {scan.get('puissance_dbm', 0)} dBm")
        details.append(f"  • Profondeur max: {scan.get('profondeur_max_cm', 0)} cm")
        details.append("")
        
        # Cavités
        cavites = scan.get('cavites', [])
        details.append(f"CAVITÉS DÉTECTÉES: {len(cavites)}")
        details.append("")
        
        if cavites:
            for i, cav in enumerate(cavites, 1):
                details.append(f"  Cavité #{i}:")
                details.append(f"    • Taille: {cav.get('taille_cm', 0)} cm")
                details.append(f"    • Profondeur: {cav.get('profondeur_cm', 0)} cm")
                details.append(f"    • Amplitude: {cav.get('amplitude_db', 0)} dB")
                details.append("")
        
        details.append("═" * 50)
        
        self.text_details.setText("\n".join(details))
    
    def supprimer_scan(self):
        """Supprime scan sélectionné"""
        current = self.list_scans.currentItem()
        
        if not current:
            msg = QMessageBox(self)
            msg.setWindowTitle("Aucune sélection")
            msg.setText("Veuillez sélectionner un scan à supprimer.")
            msg.setStyleSheet(f"""
                QMessageBox {{
                    background: {CYBER_PANEL};
                    color: {CYBER_TEXT};
                }}
                QPushButton {{
                    background: {CYBER_PINK};
                    color: white;
                    border: 2px solid {CYBER_PINK};
                    border-radius: 5px;
                    padding: 8px 15px;
                }}
            """)
            msg.exec_()
            return
        
        # Confirmation Cyberpunk
        msg = QMessageBox(self)
        msg.setWindowTitle("Confirmer suppression")
        msg.setText("Supprimer ce scan définitivement ?")
        msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        msg.setStyleSheet(f"""
            QMessageBox {{
                background: {CYBER_PANEL};
                color: {CYBER_TEXT};
            }}
            QPushButton {{
                background: {CYBER_PINK};
                color: white;
                border: 2px solid {CYBER_PINK};
                border-radius: 5px;
                padding: 8px 15px;
            }}
        """)
        
        if msg.exec_() == QMessageBox.Yes:
            row = self.list_scans.row(current)
            self.list_scans.takeItem(row)
            self.scans_data.pop(row)
            
            # Sauvegarder
            try:
                with open('data/scans_database.json', 'w', encoding='utf-8') as f:
                    json.dump({'scans': self.scans_data}, f, indent=2, ensure_ascii=False)
                
                self.text_details.setText("✓ Scan supprimé avec succès.")
            except Exception as e:
                self.text_details.setText(f"❌ ERREUR sauvegarde:\n{str(e)}")