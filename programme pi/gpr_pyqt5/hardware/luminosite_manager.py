"""
═══════════════════════════════════════════════════════════════════════
    GESTIONNAIRE LUMINOSITÉ ÉCRAN - RASPBERRY PI 5
═══════════════════════════════════════════════════════════════════════
    
    Contrôle la luminosité de l'écran officiel Raspberry Pi
    via le système de fichiers /sys/class/backlight
    
    Luminosité : 0-100%
    
═══════════════════════════════════════════════════════════════════════
"""

import os
from PyQt5.QtCore import QObject

class LuminositeManager(QObject):
    """Gestionnaire luminosité écran Raspberry Pi"""
    
    # Chemins système pour contrôle luminosité
    BACKLIGHT_PATH = "/sys/class/backlight/10-0045"  # Écran officiel RPi
    BRIGHTNESS_FILE = "brightness"
    MAX_BRIGHTNESS_FILE = "max_brightness"
    
    def __init__(self, simulation=False):
        super().__init__()
        
        print("\n" + "="*70)
        print("💡 INITIALISATION LUMINOSITÉ ÉCRAN")
        print("="*70)
        
        self.simulation = simulation
        
        # Luminosité actuelle (0-100%)
        self.luminosite = 80
        
        # Valeur max hardware
        self.max_brightness_hw = 255  # Par défaut
        
        if not self.simulation:
            self._init_backlight()
        else:
            print("🔄 Mode simulation luminosité")
        
        print("="*70)
        print("✅ LUMINOSITÉ PRÊTE")
        print(f"   Luminosité : {self.luminosite}%")
        print("="*70)
    
    def _init_backlight(self):
        """Initialise contrôle rétro-éclairage"""
        try:
            # Vérifie si le chemin existe
            if not os.path.exists(self.BACKLIGHT_PATH):
                print(f"⚠️ Chemin backlight non trouvé : {self.BACKLIGHT_PATH}")
                print("   Essai chemins alternatifs...")
                
                # Cherche autres chemins possibles
                backlight_base = "/sys/class/backlight"
                if os.path.exists(backlight_base):
                    dirs = os.listdir(backlight_base)
                    if dirs:
                        self.BACKLIGHT_PATH = os.path.join(backlight_base, dirs[0])
                        print(f"   Trouvé : {self.BACKLIGHT_PATH}")
                    else:
                        print("   Aucun backlight trouvé, mode simulation")
                        self.simulation = True
                        return
                else:
                    print("   /sys/class/backlight n'existe pas, mode simulation")
                    self.simulation = True
                    return
            
            # Lit valeur max hardware
            max_file = os.path.join(self.BACKLIGHT_PATH, self.MAX_BRIGHTNESS_FILE)
            if os.path.exists(max_file):
                with open(max_file, 'r') as f:
                    self.max_brightness_hw = int(f.read().strip())
                print(f"   Luminosité max hardware : {self.max_brightness_hw}")
            
            # Lit luminosité actuelle
            brightness_file = os.path.join(self.BACKLIGHT_PATH, self.BRIGHTNESS_FILE)
            if os.path.exists(brightness_file):
                with open(brightness_file, 'r') as f:
                    current_hw = int(f.read().strip())
                    self.luminosite = int((current_hw / self.max_brightness_hw) * 100)
                print(f"   Luminosité actuelle : {self.luminosite}%")
            
        except Exception as e:
            print(f"⚠️ Erreur init luminosité : {e}")
            print("   Passage en mode simulation")
            self.simulation = True
    
    def set_luminosite(self, pourcentage):
        """
        Définit luminosité écran (0-100%)
        
        Args:
            pourcentage (int): Luminosité 0 à 100%
        """
        self.luminosite = max(10, min(100, pourcentage))  # Min 10% pour éviter écran noir
        
        if self.simulation:
            print(f"💡 Luminosité : {self.luminosite}% (simulation)")
            return
        
        try:
            # Convertit % en valeur hardware
            brightness_hw = int((self.luminosite / 100) * self.max_brightness_hw)
            
            # Écrit dans fichier système
            brightness_file = os.path.join(self.BACKLIGHT_PATH, self.BRIGHTNESS_FILE)
            
            # Nécessite sudo ou permissions correctes
            with open(brightness_file, 'w') as f:
                f.write(str(brightness_hw))
            
            print(f"💡 Luminosité réglée : {self.luminosite}% (HW: {brightness_hw}/{self.max_brightness_hw})")
            
        except PermissionError:
            print(f"⚠️ Permission refusée pour modifier luminosité")
            print(f"   Solution : sudo chmod 666 {brightness_file}")
            print(f"   Ou ajouter user au groupe 'video'")
        except Exception as e:
            print(f"⚠️ Erreur réglage luminosité : {e}")
    
    def get_luminosite(self):
        """Retourne luminosité actuelle (%)"""
        return self.luminosite
    
    def augmenter(self, step=10):
        """Augmente luminosité"""
        nouvelle = min(100, self.luminosite + step)
        self.set_luminosite(nouvelle)
    
    def diminuer(self, step=10):
        """Diminue luminosité"""
        nouvelle = max(10, self.luminosite - step)
        self.set_luminosite(nouvelle)
    
    def luminosite_auto(self):
        """
        Règle luminosité automatiquement selon heure
        (optionnel, à développer avec capteur de lumière ambiante)
        """
        from datetime import datetime
        
        heure = datetime.now().hour
        
        # Nuit (22h-6h) : 30%
        if heure >= 22 or heure < 6:
            self.set_luminosite(30)
        # Jour (6h-22h) : 80%
        else:
            self.set_luminosite(80)


# ═══════════════════════════════════════════════════════════════════
# 🔧 CONFIGURATION PERMISSIONS (À FAIRE UNE FOIS)
# ═══════════════════════════════════════════════════════════════════

def configurer_permissions():
    """
    Instructions pour configurer les permissions
    À exécuter UNE FOIS au setup du système
    """
    print("\n" + "="*70)
    print("🔧 CONFIGURATION PERMISSIONS LUMINOSITÉ")
    print("="*70)
    print("\nPour permettre au programme de contrôler la luminosité,")
    print("exécutez ces commandes (une seule fois) :\n")
    print("1. Trouver le chemin backlight :")
    print("   ls /sys/class/backlight/")
    print()
    print("2. Donner permissions (remplacer XX-XXXX par votre backlight) :")
    print("   sudo chmod 666 /sys/class/backlight/XX-XXXX/brightness")
    print()
    print("3. OU ajouter user au groupe video (persiste après reboot) :")
    print("   sudo usermod -a -G video $USER")
    print("   sudo chmod 664 /sys/class/backlight/XX-XXXX/brightness")
    print("   sudo chgrp video /sys/class/backlight/XX-XXXX/brightness")
    print()
    print("4. Créer udev rule pour permissions automatiques :")
    print("   sudo nano /etc/udev/rules.d/backlight.rules")
    print()
    print("   Ajouter cette ligne :")
    print('   SUBSYSTEM=="backlight", RUN+="/bin/chmod 666 /sys/class/backlight/%k/brightness"')
    print()
    print("5. Redémarrer pour appliquer :")
    print("   sudo reboot")
    print("="*70)


# Test
if __name__ == "__main__":
    print("\n🧪 TEST LUMINOSITÉ\n")
    
    lum = LuminositeManager(simulation=True)
    
    print("\n1. Test valeurs...")
    for val in [20, 40, 60, 80, 100]:
        lum.set_luminosite(val)
        time.sleep(0.5)
    
    print("\n2. Test augmentation/diminution...")
    lum.set_luminosite(50)
    lum.augmenter(20)
    lum.diminuer(10)
    
    print("\n3. Test mode auto...")
    lum.luminosite_auto()
    
    print("\n✅ Test terminé")
    print("\n📝 Pour configurer les permissions sur Raspberry Pi :")
    configurer_permissions()
