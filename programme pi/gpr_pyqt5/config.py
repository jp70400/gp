# config.py
"""
═══════════════════════════════════════════════════════════════════
    CONFIGURATION SYSTÈME GPR - DÉTECTEUR DE CAVITÉS
═══════════════════════════════════════════════════════════════════
    
    Projet : GPR faible profondeur pour mine souterraine
    Profondeur cible : 50 cm à 1 mètre
    Environnement : Roche variable (sélectionnable)
    Puissance émission : 10mW (sans amplificateurs)
    
    Ce fichier contient TOUTES les valeurs de configuration.
    Modifiez les valeurs ici plutôt que dans le code principal.
    
    NOTE : "e6" signifie "× 1 million"
           Exemple : 433e6 = 433 000 000 Hz = 433 MHz
    
═══════════════════════════════════════════════════════════════════
"""

import os

# ═══════════════════════════════════════════════════════════════════
# 🎯 PARAMÈTRES INTERFACE UTILISATEUR
# ═══════════════════════════════════════════════════════════════════

# Type de scan sélectionné (modifié depuis l'interface)
SCAN_TYPE = "static"  # "static", "detecteur", "2d", "3d"

# Type de roche sélectionné
ROCHE_ACTUELLE = "Calcaire"  # Modifié depuis l'interface

# Base de données des roches (vitesse en m/s)
ROCHES_DATABASE = {
    "Granite": {"vitesse": 120000000, "permittivite": 5.0},
    "Calcaire": {"vitesse": 100000000, "permittivite": 7.0},
    "Grès": {"vitesse": 110000000, "permittivite": 6.0},
    "Argile": {"vitesse": 80000000, "permittivite": 12.0},
    "Basalte": {"vitesse": 130000000, "permittivite": 4.5},
    "Schiste": {"vitesse": 95000000, "permittivite": 8.0},
}


# Variables pour l'interface (modifiées depuis page_options.py)
PUISSANCE_TX = 10                # Puissance TX en dBm
GAIN_LNA = 20                    # Gain LNA
GAIN_VGA = 20                    # Gain VGA
PROFONDEUR_MAX_AFFICHAGE = 100   # Profondeur max affichage en cm
LEDS_ENABLED = True              # LEDs activées
SON = 50                         # Volume sonore (0-100)
VOLUME = 50                      # Alias pour SON
SCAN_3D_NB_LIGNES = 10           # Nombre de lignes scan 3D
SCAN_3D_ESPACEMENT_CM = 10       # Espacement entre lignes en cm

# ═══════════════════════════════════════════════════════════════════
# 📡 FRÉQUENCES D'ÉMISSION
# ═══════════════════════════════════════════════════════════════════

# Fréquences disponibles (en Hertz)
# e6 = millions → 433e6 = 433 000 000 Hz
FREQ_433MHz = 433e6      # 433 MHz - Bande ISM, légal 10mW
FREQ_868MHz = 868e6      # 868 MHz - Bande ISM, légal 25mW

# Fréquence par défaut au démarrage
FREQ_DEFAUT = FREQ_433MHz

# Fréquence sélectionnée (modifié depuis l'interface, en MHz)
FREQUENCE_MHZ = 433  # 433 ou 868 MHz

# Largeur de bande du chirp (en Hz)
LARGEUR_CHIRP = 100e6    # 100 MHz (±50 MHz autour de la fréquence centrale)


# ═══════════════════════════════════════════════════════════════════
# ⚡ PUISSANCES ET GAINS - ÉMISSION (TX)
# ═══════════════════════════════════════════════════════════════════

# HackRF TX
TX_POWER_DBM = 10        # +10 dBm = 10 mW (sortie HackRF)
TX_VGA_GAIN = 20         # Gain VGA interne (0-47 dB)
TX_AMP_ENABLE = False    # Amplificateur interne 14dB : OFF

# Atténuateur émission
ATTEN_TX = 2             # Atténuateur 2 dB après HackRF TX

# Puissance réelle à l'antenne TX
# Calcul : +10 dBm (HackRF) - 2 dB (atten) = +8 dBm = 6.3 mW
PUISSANCE_ANTENNE_TX = TX_POWER_DBM - ATTEN_TX  # +8 dBm


# ═══════════════════════════════════════════════════════════════════
# 📶 GAINS ET PROTECTION - RÉCEPTION (RX)
# ═══════════════════════════════════════════════════════════════════

# Protection limiteur
LIMITEUR_MAX = 10        # +10 dBm (écrête les signaux forts)

# Atténuateur AVANT LNA
ATTEN_RX_AVANT_LNA = 15  # 15 dB (protection saturation LNA)

# LNA phsique(Low Noise Amplifier)
GAIN_LNA = 30            # 30 dB de gain
NOISE_FIGURE_LNA = 3     # Figure de bruit 3 dB

# Atténuateur APRÈS LNA (CONFIRMÉ)
ATTEN_RX_APRES_LNA = 50  # 50 dB juste avant HackRF RX ✅

# HackRF RX
RX_LNA_GAIN = 40         # Gain LNA interne HackRF (0-40 dB)
RX_VGA_GAIN = 20         # Gain VGA interne HackRF (0-62 dB)

# Gain net de la chaîne RX (calculé automatiquement)
# Antenne +12 dB - Atten 15 dB + LNA 30 dB - Atten 50 dB = -23 dB
GAIN_NET_RX = 12 - ATTEN_RX_AVANT_LNA + GAIN_LNA - ATTEN_RX_APRES_LNA


# ═══════════════════════════════════════════════════════════════════
# 🔬 MODULE OCXO - RÉFÉRENCE HORLOGE 10 MHz
# ═══════════════════════════════════════════════════════════════════

# Module OCXO (Oven Controlled Crystal Oscillator)
OCXO_PRESENT = True              # True = OCXO connecté aux HackRF
OCXO_FREQ = 10e6                 # 10 MHz référence
OCXO_STABILITE = 1e-9            # Stabilité typique OCXO (1 ppb)

# Configuration HackRF avec OCXO
HACKRF_CLKIN_ENABLE = True       # Active entrée horloge externe
HACKRF_CLKOUT_ENABLE = False     # Désactive sortie horloge

# Note : L'OCXO améliore la stabilité fréquentielle des HackRF
# Particulièrement important pour la cohérence phase TX/RX


# ═══════════════════════════════════════════════════════════════════
# 🪨 TYPES DE ROCHES ET VITESSES DES ONDES
# ═══════════════════════════════════════════════════════════════════

# Base de données des types de roches
ROCHES_DATABASE = {
    'silice_seche': {
        'nom': 'Silice sèche',
        'vitesse': 10e7,        # 100 000 000 m/s
        'permittivite': 4.0,
        'attenuation': 0.5,     # dB/m
        'couleur': '#f4a460',   # Couleur pour interface
        'description': 'Sable sec, grès, quartz'
    },
    'granit_sec': {
        'nom': 'Granit sec',
        'vitesse': 5e7,         # 50 000 000 m/s
        'permittivite': 6.0,
        'attenuation': 1.0,
        'couleur': '#708090',
        'description': 'Granite, roche dure cristalline'
    },
    'calcaire_sec': {
        'nom': 'Calcaire sec',
        'vitesse': 4e7,         # 40 000 000 m/s
        'permittivite': 7.0,
        'attenuation': 1.5,
        'couleur': '#f5f5dc',
        'description': 'Calcaire, craie, roche sédimentaire'
    },
    'argile_seche': {
        'nom': 'Argile sèche',
        'vitesse': 3.5e7,       # 35 000 000 m/s
        'permittivite': 8.0,
        'attenuation': 2.0,
        'couleur': '#8b4513',
        'description': 'Sol argileux sec'
    },
    'basalte': {
        'nom': 'Basalte',
        'vitesse': 6e7,         # 60 000 000 m/s
        'permittivite': 8.0,
        'attenuation': 1.2,
        'couleur': '#2f4f4f',
        'description': 'Roche volcanique dense'
    },
    'schiste': {
        'nom': 'Schiste',
        'vitesse': 4.5e7,       # 45 000 000 m/s
        'permittivite': 7.5,
        'attenuation': 1.8,
        'couleur': '#696969',
        'description': 'Roche métamorphique feuilletée'
    },
    'granit_humide': {
        'nom': 'Granit humide',
        'vitesse': 3.5e7,       # 35 000 000 m/s
        'permittivite': 15.0,
        'attenuation': 5.0,
        'couleur': '#4682b4',
        'description': 'Granite saturé en eau'
    },
    'sol_humide': {
        'nom': 'Sol humide',
        'vitesse': 2.5e7,       # 25 000 000 m/s
        'permittivite': 20.0,
        'attenuation': 8.0,
        'couleur': '#8b7355',
        'description': 'Terre humide, boue'
    },
    'personnalise': {
        'nom': 'Personnalisé',
        'vitesse': 10e7,        # Valeur par défaut modifiable
        'permittivite': 4.0,
        'attenuation': 0.5,
        'couleur': '#ffffff',
        'description': 'Paramètres personnalisés'
    }
}

# Type de roche par défaut (à modifier selon votre mine)
TYPE_ROCHE_DEFAUT = 'silice_seche'

# Roche actuellement sélectionnée (modifiable via interface)
ROCHE_ACTUELLE = TYPE_ROCHE_DEFAUT

# Liste des roches disponibles pour l'interface
ROCHES_DISPONIBLES = list(ROCHES_DATABASE.keys())


# ═══════════════════════════════════════════════════════════════════
# 📏 PARAMÈTRES PHYSIQUES ET DÉTECTION
# ═══════════════════════════════════════════════════════════════════

# Profondeurs de détection
PROFONDEUR_MIN = 0.1     # 10 cm minimum (trop proche = couplage)
PROFONDEUR_MAX = 1.5     # 1.5 mètres maximum visé
PROFONDEUR_CIBLE = 0.5   # 50 cm objectif principal

# Vitesse air (pour cavités)
VITESSE_AIR = 3e8        # 300 000 000 m/s


# ═══════════════════════════════════════════════════════════════════
# 🎛️ PARAMÈTRES D'ACQUISITION
# ═══════════════════════════════════════════════════════════════════

# Échantillonnage
# e6 = millions → 20e6 = 20 000 000 échantillons/seconde
SAMPLE_RATE = 20e6       # 20 MS/s (méga-échantillons/seconde)
NB_SAMPLES = 20000       # Nombre d'échantillons par trace

# Durée du pulse émis
# e-6 = millionième → 1e-6 = 0.000001 seconde
DUREE_PULSE = 1e-6       # 1 microseconde (1 µs)

# Délai avant capture (temps mort TX→RX)
DELAI_TX_RX = 0.0001     # 100 µs (0.1 ms)

# Moyennage des traces (améliore SNR)
NB_MOYENNAGE = 64        # 64 traces moyennées
                         # Gain théorique : +10*log10(64) = +18 dB

# Seuil de détection (en % du signal max)
SEUIL_DETECTION = 0.30   # 30% du pic maximum


# ═══════════════════════════════════════════════════════════════════
# 📊 MODES DE SCAN
# ═══════════════════════════════════════════════════════════════════

# Types de scan disponibles
MODES_SCAN = {
    '2D': {
        'nom': 'Scan 2D',
        'description': 'Scan simple avec résultats en direct',
        'temps_estime': '2-5 secondes',
        'affichage': 'Temps réel'
    },
    '3D': {
        'nom': 'Scan 3D',
        'description': 'Scan multi-passes sur cadrillage',
        'temps_estime': '30-60 secondes',
        'affichage': 'Reconstruction 3D'
    }
}

# Mode par défaut
MODE_SCAN_DEFAUT = '2D'

# Paramètres scan 3D
SCAN_3D_NB_LIGNES = 10       # Nombre de lignes du cadrillage
SCAN_3D_NB_COLONNES = 10     # Nombre de colonnes
SCAN_3D_ESPACEMENT = 0.05    # Espacement entre points (5 cm)
SCAN_3D_AUTO = True          # Démarrage auto des passes


# ═══════════════════════════════════════════════════════════════════
# 🔍 ZOOM ET RÉSOLUTION D'AFFICHAGE
# ═══════════════════════════════════════════════════════════════════

# Profondeur affichée (zoom)
PROFONDEUR_AFFICHAGE_MIN = 0.0   # Début de la zone affichée (m)
PROFONDEUR_AFFICHAGE_MAX = 1.5   # Fin de la zone affichée (m)

# Fonction pour zoomer sur une zone spécifique
def set_zoom_profondeur(prof_min, prof_max):
    """
    Ajuste la zone de profondeur affichée
    Exemple : set_zoom_profondeur(0, 0.3) → Affiche seulement 0-30cm
    """
    global PROFONDEUR_AFFICHAGE_MIN, PROFONDEUR_AFFICHAGE_MAX
    PROFONDEUR_AFFICHAGE_MIN = prof_min
    PROFONDEUR_AFFICHAGE_MAX = prof_max
    print(f"🔍 Zoom : {prof_min*100:.0f}-{prof_max*100:.0f} cm")

# Presets de zoom
ZOOM_PRESETS = {
    'tout': (0.0, 1.5),      # Affiche tout (0-150cm)
    'proche': (0.0, 0.5),    # Zone proche (0-50cm)
    'moyen': (0.3, 0.8),     # Zone moyenne (30-80cm)
    'profond': (0.8, 1.5),   # Zone profonde (80-150cm)
    'personnalise': (0.0, 0.3)  # À modifier selon besoin
}

# Résolution verticale de l'affichage
RESOLUTION_VERTICALE = 'auto'    # 'auto', 'haute', 'moyenne', 'basse'

RESOLUTION_CONFIGS = {
    'haute': 1000,      # 1000 pixels verticaux
    'moyenne': 500,     # 500 pixels
    'basse': 250,       # 250 pixels
    'auto': 'calculé'   # Calculé selon profondeur affichée
}


# ═══════════════════════════════════════════════════════════════════
# 🔌 PINS GPIO RASPBERRY PI
# ═══════════════════════════════════════════════════════════════════

# LED indicateurs
PIN_LED_STATUS = 22      # GPIO 22 - LED état général (vert)
PIN_LED_TX = 23          # GPIO 23 - LED émission en cours (rouge)
PIN_LED_RX = 24          # GPIO 24 - LED réception en cours (bleu)

# Relais alimentation (si vous réintégrez les amplis plus tard)
PIN_RELAIS_AMPLI = 18    # GPIO 18 - Relais 28V amplis (réservé)

# Boutons physiques (optionnel)
PIN_BOUTON_START = 5     # GPIO 5 - Bouton démarrage scan
PIN_BOUTON_STOP = 6      # GPIO 6 - Bouton arrêt urgence


# ═══════════════════════════════════════════════════════════════════
# 🖥️ INTERFACE UTILISATEUR
# ═══════════════════════════════════════════════════════════════════

# Taille écran tactile 7 pouces (CONFIRMÉ)
LARGEUR_ECRAN = 840      # pixels ✅
HAUTEUR_ECRAN = 480      # pixels ✅

# Couleurs interface (style terminal/hacker)
COULEUR_FOND = "#1a1a1a"         # Gris très foncé
COULEUR_TEXTE = "#00ff00"        # Vert type "Matrix"
COULEUR_TITRE = "#00ffff"        # Cyan
COULEUR_ALERTE = "#ff0000"       # Rouge
COULEUR_OK = "#00ff00"           # Vert
COULEUR_WARNING = "#ffaa00"      # Orange

# Polices
POLICE_TITRE = ("Arial", 24, "bold")
POLICE_NORMALE = ("Arial", 16)
POLICE_BOUTON = ("Arial", 18, "bold")
POLICE_CODE = ("Courier", 14)

# Mode plein écran
FULLSCREEN = True        # True sur Raspberry Pi, False pour tests sur PC


# ═══════════════════════════════════════════════════════════════════
# 📊 GRAPHIQUES ET VISUALISATION
# ═══════════════════════════════════════════════════════════════════

# Paramètres graphiques
GRAPH_DPI = 100          # Résolution graphique
GRAPH_STYLE = 'dark_background'  # Style matplotlib

# Colormap pour B-scan
COLORMAP_BSCAN = 'gray'  # Autres options : 'viridis', 'plasma', 'hot'

# Limites d'affichage
AMPLITUDE_MAX = 1.0      # Normalisation amplitude maximale


# ═══════════════════════════════════════════════════════════════════
# 💾 STOCKAGE ET SAUVEGARDE DES DONNÉES
# ═══════════════════════════════════════════════════════════════════

# IMPORTANT : Configuration stockage Raspberry Pi 5
# - OS : Micro SD card
# - Programme GPR : NVMe M.2
# - Sauvegardes : NVMe M.2

# Point de montage NVMe (à adapter selon votre config)
NVME_MOUNT_POINT = "/mnt/nvme"   # Point de montage NVMe
                                  # Vérifier avec : lsblk

# Chemins de sauvegarde sur NVMe
DOSSIER_DONNEES = os.path.join(NVME_MOUNT_POINT, "gpr_data/")
DOSSIER_SCANS = os.path.join(DOSSIER_DONNEES, "scans/")
DOSSIER_LOGS = os.path.join(DOSSIER_DONNEES, "logs/")
DOSSIER_EXPORT = os.path.join(DOSSIER_DONNEES, "exports/")

# Gestion automatique des sauvegardes
MAX_SAUVEGARDES = 10     # Nombre maximum de sauvegardes conservées
                         # Les plus anciennes sont supprimées automatiquement

AUTO_DELETE_OLD = True   # True = suppression auto des vieilles sauvegardes

# Format de sauvegarde
FORMAT_DONNEES = "npz"   # Format NumPy compressé (.npz)
                         # Autres : "csv", "hdf5"

# Nommage automatique des fichiers
PREFIXE_FICHIER = "gpr_scan_"
FORMAT_DATE = "%Y%m%d_%H%M%S"  # Exemple : gpr_scan_20251010_143052.npz

# Compression des sauvegardes
COMPRESSION_ACTIVE = True       # True = compresse les fichiers .npz
COMPRESSION_NIVEAU = 6          # 0-9 (9 = maximum)


# ═══════════════════════════════════════════════════════════════════
# ⚙️ PARAMÈTRES SYSTÈME
# ═══════════════════════════════════════════════════════════════════

# Timeout et délais
TIMEOUT_HACKRF = 5.0     # Secondes avant timeout HackRF
DELAI_INIT_GPIO = 0.5    # Délai après init GPIO (secondes)
DELAI_CHANGEMENT_FREQ = 0.1  # Délai après changement fréquence

# Préchauffage amplis (si réintégrés plus tard)
DELAI_PRECHAUFFAGE_AMPLI = 60  # 60 secondes avant scan (non utilisé)

# USB
USB_VENDOR_HACKRF = 0x1d50     # Vendor ID HackRF
USB_PRODUCT_HACKRF = 0x6089    # Product ID HackRF

# Limites sécurité
TEMP_MAX_AMPLI = 70      # °C maximum amplis (si réintégrés)
TENSION_MIN_BATTERIE = 11.0  # Volts minimum batterie


# ═══════════════════════════════════════════════════════════════════
# 🔧 MODE DEBUG ET DÉVELOPPEMENT
# ═══════════════════════════════════════════════════════════════════

# Activer les modes debug
DEBUG_MODE = True        # Active messages debug détaillés
SIMULATION_MODE = False  # True = fonctionne SANS matériel (test)
VERBOSE = True           # Affiche toutes les étapes

# Tests unitaires
TEST_GPIO = False        # True = teste GPIO au démarrage
TEST_HACKRF = False      # True = teste HackRF au démarrage
TEST_OCXO = False        # True = teste stabilité OCXO


# ═══════════════════════════════════════════════════════════════════
# 📋 MESSAGES SYSTÈME
# ═══════════════════════════════════════════════════════════════════

MESSAGES = {
    'demarrage': "🚀 Système GPR en cours de démarrage...",
    'pret': "✅ Système prêt - En attente de commande",
    'scan_start': "▶️ Scan en cours...",
    'scan_done': "✅ Scan terminé avec succès",
    'erreur': "❌ Erreur système",
    'warning': "⚠️ Attention",
    'freq_433': "📡 Fréquence : 433 MHz",
    'freq_868': "📡 Fréquence : 868 MHz",
    'ocxo_ok': "🔬 OCXO synchronisé",
    'stockage_plein': "💾 Espace stockage faible",
    'sauvegarde_ok': "💾 Sauvegarde créée",
    'sauvegarde_delete': "🗑️ Anciennes sauvegardes supprimées"
}


# ═══════════════════════════════════════════════════════════════════
# 📐 CALCULS AUTOMATIQUES (ne pas modifier)
# ═══════════════════════════════════════════════════════════════════

import math

# Temps de parcours pour profondeur max
def get_temps_max():
    """Calcule le temps max selon la roche actuelle"""
    vitesse = ROCHES_DATABASE[ROCHE_ACTUELLE]['vitesse']
    return (2 * PROFONDEUR_MAX) / vitesse

# Nombre d'échantillons pour profondeur max
SAMPLES_PROFONDEUR_MAX = int(get_temps_max() * SAMPLE_RATE) if 'get_temps_max' in dir() else 20000

# Résolution en profondeur (théorique)
def get_resolution_theorique():
    """Calcule la résolution selon la roche actuelle"""
    vitesse = ROCHES_DATABASE[ROCHE_ACTUELLE]['vitesse']
    return vitesse / (2 * LARGEUR_CHIRP)

# Gain total moyennage (dB)
GAIN_MOYENNAGE_DB = 10 * math.log10(NB_MOYENNAGE)  # +18 dB pour 64 traces


# ═══════════════════════════════════════════════════════════════════
# 🛠️ FONCTIONS UTILITAIRES
# ═══════════════════════════════════════════════════════════════════

def get_vitesse_roche():
    """Retourne la vitesse de la roche actuelle"""
    return ROCHES_DATABASE[ROCHE_ACTUELLE]['vitesse']

def get_info_roche():
    """Retourne toutes les infos de la roche actuelle"""
    return ROCHES_DATABASE[ROCHE_ACTUELLE]

def changer_roche(type_roche):
    """Change le type de roche utilisé"""
    global ROCHE_ACTUELLE
    if type_roche in ROCHES_DATABASE:
        ROCHE_ACTUELLE = type_roche
        print(f"✅ Roche changée : {ROCHES_DATABASE[type_roche]['nom']}")
        print(f"   Vitesse : {ROCHES_DATABASE[type_roche]['vitesse']/1e7:.1f} × 10^7 m/s")
        return True
    else:
        print(f"❌ Type de roche inconnu : {type_roche}")
        return False

def set_vitesse_personnalisee(vitesse_ms):
    """Définit une vitesse personnalisée (en m/s)"""
    ROCHES_DATABASE['personnalise']['vitesse'] = vitesse_ms
    changer_roche('personnalise')

def creer_dossiers():
    """Crée les dossiers de sauvegarde si inexistants"""
    os.makedirs(DOSSIER_SCANS, exist_ok=True)
    os.makedirs(DOSSIER_LOGS, exist_ok=True)
    os.makedirs(DOSSIER_EXPORT, exist_ok=True)
    print(f"✅ Dossiers créés sur NVMe : {NVME_MOUNT_POINT}")

def nettoyer_vieilles_sauvegardes():
    """
    Supprime automatiquement les sauvegardes au-delà de MAX_SAUVEGARDES
    Garde les 10 plus récentes
    """
    if not AUTO_DELETE_OLD:
        return
    
    try:
        # Liste tous les fichiers de scan
        fichiers = [f for f in os.listdir(DOSSIER_SCANS) 
                   if f.startswith(PREFIXE_FICHIER) and f.endswith(f'.{FORMAT_DONNEES}')]
        
        # Trie par date (plus récent en premier)
        fichiers.sort(reverse=True)
        
        # Supprime les fichiers au-delà de MAX_SAUVEGARDES
        if len(fichiers) > MAX_SAUVEGARDES:
            for fichier in fichiers[MAX_SAUVEGARDES:]:
                chemin = os.path.join(DOSSIER_SCANS, fichier)
                os.remove(chemin)
                print(f"🗑️ Supprimé : {fichier}")
            
            nb_supprimes = len(fichiers) - MAX_SAUVEGARDES
            print(f"✅ {nb_supprimes} anciennes sauvegardes supprimées")
    
    except Exception as e:
        print(f"⚠️ Erreur nettoyage sauvegardes : {e}")


# ═══════════════════════════════════════════════════════════════════
# ✅ VALIDATION CONFIGURATION
# ═══════════════════════════════════════════════════════════════════

def valider_config():
    """
    Vérifie que la configuration est cohérente
    Affiche des warnings si des valeurs semblent incorrectes
    
    C'est comme un copilote qui vous dit :
    "Attention, ces réglages peuvent poser problème !"
    """
    warnings = []
    
    # Vérifications matériel
    if PROFONDEUR_MAX > 2.0:
        warnings.append("⚠️ PROFONDEUR_MAX > 2m : Difficile avec 10mW")
    
    if NB_MOYENNAGE < 16:
        warnings.append("⚠️ NB_MOYENNAGE < 16 : SNR peut être insuffisant")
    
    if ATTEN_RX_APRES_LNA < 40:
        warnings.append("⚠️ ATTEN_RX_APRES_LNA < 40dB : Risque saturation HackRF")
    
    if TX_POWER_DBM > 10:
        warnings.append("⚠️ TX_POWER > 10dBm : Dépasse limite ISM 433MHz")
    
    # Vérification stockage NVMe
    if not os.path.exists(NVME_MOUNT_POINT):
        warnings.append(f"⚠️ NVMe non monté : {NVME_MOUNT_POINT}")
    
    # Vérification OCXO
    if OCXO_PRESENT and not HACKRF_CLKIN_ENABLE:
        warnings.append("⚠️ OCXO présent mais CLKIN désactivé")
    
    # Vérification zoom
    if PROFONDEUR_AFFICHAGE_MAX > PROFONDEUR_MAX:
        warnings.append("⚠️ Zoom dépasse profondeur max détection")
    
    # Affichage warnings
    if warnings:
        print("\n⚠️ AVERTISSEMENTS CONFIGURATION :")
        for w in warnings:
            print(f"  {w}")
    else:
        print("✅ Configuration validée - Aucun problème détecté")
    
    return len(warnings) == 0


def afficher_resume_config():
    """
    Affiche un résumé de la configuration actuelle
    Utile pour vérifier les paramètres avant un scan
    """
    print("\n" + "="*60)
    print("📋 RÉSUMÉ CONFIGURATION GPR")
    print("="*60)
    
    print(f"\n📡 ÉMISSION:")
    print(f"  Fréquence défaut : {FREQ_DEFAUT/1e6:.0f} MHz")
    print(f"  Puissance HackRF  : {TX_POWER_DBM} dBm ({10**(TX_POWER_DBM/10):.1f} mW)")
    print(f"  Atténuateur       : {ATTEN_TX} dB")
    print(f"  Puissance antenne : {PUISSANCE_ANTENNE_TX} dBm ({10**(PUISSANCE_ANTENNE_TX/10):.1f} mW)")
    
    print(f"\n📶 RÉCEPTION:")
    print(f"  Atten avant LNA   : {ATTEN_RX_AVANT_LNA} dB")
    print(f"  Gain LNA          : {GAIN_LNA} dB")
    print(f"  Atten après LNA   : {ATTEN_RX_APRES_LNA} dB ✅")
    print(f"  Gain net RX       : {GAIN_NET_RX} dB")
    
    print(f"\n🔬 OCXO:")
    print(f"  Présent           : {'Oui ✅' if OCXO_PRESENT else 'Non'}")
    if OCXO_PRESENT:
        print(f"  Fréquence         : {OCXO_FREQ/1e6:.0f} MHz")
        print(f"  Stabilité         : {OCXO_STABILITE} (1 ppb)")
    
    print(f"\n🪨 ROCHE:")
    roche_info = ROCHES_DATABASE[ROCHE_ACTUELLE]
    print(f"  Type              : {roche_info['nom']}")
    print(f"  Vitesse           : {roche_info['vitesse']/1e7:.1f} × 10^7 m/s")
    print(f"  Atténuation       : {roche_info['attenuation']} dB/m")
    
    print(f"\n📏 DÉTECTION:")
    print(f"  Profondeur cible  : {PROFONDEUR_CIBLE*100:.0f} cm")
    print(f"  Profondeur max    : {PROFONDEUR_MAX*100:.0f} cm")
    print(f"  Résolution théo.  : {get_resolution_theorique()*100:.1f} cm")
    
    print(f"\n📊 SCAN:")
    print(f"  Mode par défaut   : {MODES_SCAN[MODE_SCAN_DEFAUT]['nom']}")
    print(f"  Scan 3D           : {SCAN_3D_NB_LIGNES}×{SCAN_3D_NB_COLONNES} points")
    
    print(f"\n🔍 AFFICHAGE:")
    print(f"  Zoom profondeur   : {PROFONDEUR_AFFICHAGE_MIN*100:.0f}-{PROFONDEUR_AFFICHAGE_MAX*100:.0f} cm")
    print(f"  Écran             : {LARGEUR_ECRAN}×{HAUTEUR_ECRAN} pixels ✅")
    
    print(f"\n🎛️ ACQUISITION:")
    print(f"  Échantillonnage   : {SAMPLE_RATE/1e6:.0f} MS/s")
    print(f"  Moyennage         : {NB_MOYENNAGE} traces (+{GAIN_MOYENNAGE_DB:.1f} dB)")
    print(f"  Durée pulse       : {DUREE_PULSE*1e6:.1f} µs")
    
    print(f"\n💾 STOCKAGE:")
    print(f"  NVMe mount        : {NVME_MOUNT_POINT}")
    print(f"  Dossier scans     : {DOSSIER_SCANS}")
    print(f"  Max sauvegardes   : {MAX_SAUVEGARDES}")
    print(f"  Auto-nettoyage    : {'Oui ✅' if AUTO_DELETE_OLD else 'Non'}")
    
    print(f"\n🔌 GPIO:")
    print(f"  LED Status        : GPIO {PIN_LED_STATUS}")
    print(f"  LED TX/RX         : GPIO {PIN_LED_TX}/{PIN_LED_RX}")
    
    print("="*60 + "\n")


# ═══════════════════════════════════════════════════════════════════
# 🧪 TEST DU FICHIER CONFIG
# ═══════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    """
    Exécuté si vous lancez directement config.py
    Permet de tester la configuration
    """
    print("🔧 TEST DU FICHIER CONFIG.PY\n")
    
    # Explications e6
    print("📚 NOTATION SCIENTIFIQUE:")
    print(f"  433e6 = 433 × 1 000 000 = {433e6:,.0f} Hz = 433 MHz")
    print(f"  868e6 = 868 × 1 000 000 = {868e6:,.0f} Hz = 868 MHz")
    print(f"  20e6  = 20 × 1 000 000 = {20e6:,.0f} = 20 MS/s")
    
    # Affichage résumé
    afficher_resume_config()
    
    # Validation
    valider_config()
    
    # Test calculs
    print(f"\n🧮 CALCULS AUTOMATIQUES:")
    print(f"  Temps max parcours : {get_temps_max()*1e6:.2f} µs")
    print(f"  Samples nécessaires: {SAMPLES_PROFONDEUR_MAX}")
    print(f"  Gain moyennage     : +{GAIN_MOYENNAGE_DB:.1f} dB")
    
    # Test fonctions
    print(f"\n🧪 TEST FONCTIONS:")
    print("  Test changement roche...")
    changer_roche('granit_sec')
    print(f"  Nouvelle vitesse : {get_vitesse_roche()/1e7:.1f} × 10^7 m/s")
    
    print(f"\n  Test zoom...")
    set_zoom_profondeur(0, 0.3)
    
    print(f"\n✅ Fichier config.py fonctionnel !")
# ═══════════════════════════════════════════════════════════════════
# 📍 GPIO - CONFIGURATION COMPLÈTE (MISE À JOUR)
# ═══════════════════════════════════════════════════════════════════

# LED HackRF 1 (Émission)
LED_HACKRF1_VERTE = 5   # GPIO 5 (Pin 29)
LED_HACKRF1_BLEUE = 6   # GPIO 6 (Pin 31)
LED_HACKRF1_ROUGE = 13  # GPIO 13 (Pin 33)

# LED HackRF 2 (Réception)
LED_HACKRF2_VERTE = 19  # GPIO 19 (Pin 35)
LED_HACKRF2_BLEUE = 26  # GPIO 26 (Pin 37)
LED_HACKRF2_ROUGE = 21  # GPIO 21 (Pin 40)

# Encodeur roulette
GPIO_ENCODEUR_A = 17    # GPIO 17 (Pin 11)
GPIO_ENCODEUR_B = 27    # GPIO 27 (Pin 13)

# Boutons physiques (optionnels)
BOUTON_START = 7        # GPIO 7 (Pin 26)
BOUTON_STOP = 8         # GPIO 8 (Pin 24)

# 🆕 Capteurs température DS18B20 (1-Wire)
GPIO_DS18B20_HACKRF_TX = 22  # GPIO 22 (Pin 15) - Température émission
GPIO_DS18B20_HACKRF_RX = 23  # GPIO 23 (Pin 16) - Température réception

# 🆕 Capteur BMP580 (I2C)
GPIO_BMP580_SDA = 2     # GPIO 2 (Pin 3) - I2C Data
GPIO_BMP580_SCL = 3     # GPIO 3 (Pin 5) - I2C Clock
BMP580_I2C_ADDR = 0x76  # Adresse I2C par défaut

# 🆕 Haut-parleur (PWM)
GPIO_SPEAKER = 18       # GPIO 18 (Pin 12) - PWM Hardware

# ═══════════════════════════════════════════════════════════════════
# 🌡️ ALARMES TEMPÉRATURE
# ═══════════════════════════════════════════════════════════════════

TEMP_ALERTE = 70.0      # °C - Alerte avec indication module
TEMP_CRITIQUE = 80.0    # °C - Arrêt automatique TX/RX

# ═══════════════════════════════════════════════════════════════════
# 🔊 AUDIO
# ═══════════════════════════════════════════════════════════════════

VOLUME_DEFAUT = 50      # Volume par défaut (0-100%)
AUDIO_ENABLE = True     # Active/désactive sons

# ═══════════════════════════════════════════════════════════════════
# 💡 LUMINOSITÉ
# ═══════════════════════════════════════════════════════════════════

LUMINOSITE_DEFAUT = 80  # Luminosité écran par défaut (0-100%)
LUMINOSITE_MIN = 10     # Luminosité minimale (évite écran noir)

