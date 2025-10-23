"""
═══════════════════════════════════════════════════════════════════════
    GESTIONNAIRE AUDIO - HAUT-PARLEUR PWM
═══════════════════════════════════════════════════════════════════════
    
    Connexion haut-parleur :
    - GPIO 18 (Pin 12) - PWM Hardware
    - GND (Pin 14 ou autre)
    - Volume réglable 0-100%
    
    Résistance recommandée : 100Ω en série avec haut-parleur 8Ω
    
═══════════════════════════════════════════════════════════════════════
"""

import time
import threading
from PyQt5.QtCore import QObject

# Import GPIO
try:
    import RPi.GPIO as GPIO
    GPIO_DISPONIBLE = True
except ImportError:
    GPIO_DISPONIBLE = False
    print("⚠️ RPi.GPIO non disponible - Mode simulation")

class AudioManagerPWM(QObject):
    """Gestionnaire audio avec haut-parleur PWM sur GPIO 18"""
    
    # GPIO pour haut-parleur (PWM Hardware)
    PIN_SPEAKER = 18  # GPIO 18 (Pin 12) - PWM0
    
    def __init__(self, simulation=False):
        super().__init__()
        
        print("\n" + "="*70)
        print("🔊 INITIALISATION AUDIO PWM")
        print("="*70)
        
        self.simulation = simulation or not GPIO_DISPONIBLE
        
        # Volume (0-100)
        self.volume = 50
        self.mute = False
        
        # PWM pour haut-parleur
        self.pwm_speaker = None
        
        if not self.simulation:
            self._init_gpio()
        else:
            print("🔄 Mode simulation audio")
        
        print("="*70)
        print("✅ AUDIO PWM PRÊT")
        print(f"   Volume : {self.volume}%")
        print("="*70)
    
    def _init_gpio(self):
        """Initialise GPIO PWM pour haut-parleur"""
        GPIO.setmode(GPIO.BCM)
        GPIO.setwarnings(False)
        
        # Configure pin en sortie
        GPIO.setup(self.PIN_SPEAKER, GPIO.OUT)
        
        # PWM 1000 Hz (fréquence porteuse)
        self.pwm_speaker = GPIO.PWM(self.PIN_SPEAKER, 1000)
        self.pwm_speaker.start(0)  # Duty cycle 0% = silence
        
        print(f"   GPIO {self.PIN_SPEAKER} (Pin 12) : PWM haut-parleur")
    
    def set_volume(self, volume):
        """
        Définit volume (0-100)
        
        Args:
            volume (int): Volume 0 à 100
        """
        self.volume = max(0, min(100, volume))
        print(f"🔊 Volume : {self.volume}%")
    
    def get_volume(self):
        """Retourne volume actuel"""
        return self.volume
    
    def set_mute(self, mute):
        """Active/désactive muet"""
        self.mute = mute
        if mute:
            self._stop_sound()
        print(f"🔇 Muet : {'OUI' if mute else 'NON'}")
    
    def _play_tone(self, frequency, duration_ms):
        """
        Joue une tonalité
        
        Args:
            frequency (int): Fréquence en Hz
            duration_ms (int): Durée en millisecondes
        """
        if self.mute:
            return
        
        if self.simulation:
            print(f"🔊 BIP {frequency}Hz pendant {duration_ms}ms (volume {self.volume}%)")
            return
        
        try:
            # Change fréquence PWM
            self.pwm_speaker.ChangeFrequency(frequency)
            
            # Duty cycle selon volume (0-50% max pour éviter distorsion)
            duty_cycle = (self.volume / 100) * 50
            self.pwm_speaker.ChangeDutyCycle(duty_cycle)
            
            # Attend durée
            time.sleep(duration_ms / 1000.0)
            
            # Stop
            self.pwm_speaker.ChangeDutyCycle(0)
            
        except Exception as e:
            print(f"⚠️ Erreur lecture audio : {e}")
    
    def _stop_sound(self):
        """Arrête le son"""
        if not self.simulation and self.pwm_speaker:
            self.pwm_speaker.ChangeDutyCycle(0)
    
    # ================================================================
    # SONS SYSTÈME
    # ================================================================
    
    def bip_detection(self, qualite='MOYENNE'):
        """
        Bip détection cavité
        
        Args:
            qualite (str): EXCELLENTE, MOYENNE, FAIBLE
        """
        if qualite == 'EXCELLENTE':
            self._play_tone(2000, 300)  # Aigu
        elif qualite == 'MOYENNE':
            self._play_tone(1000, 200)
        else:  # FAIBLE
            self._play_tone(500, 150)   # Grave
    
    def bip_profondeur(self, profondeur_cm):
        """
        Bip dont la fréquence varie avec profondeur
        
        Args:
            profondeur_cm (float): Profondeur en cm
        """
        # Plus c'est profond, plus c'est grave
        freq = int(2000 - (profondeur_cm / 150 * 1500))
        freq = max(200, min(3000, freq))
        self._play_tone(freq, 150)
    
    def bip_alerte_temperature(self):
        """Bip alerte température 70°C"""
        for _ in range(3):
            self._play_tone(1500, 100)
            time.sleep(0.05)
            self._play_tone(2000, 100)
            time.sleep(0.1)
    
    def bip_critique_temperature(self):
        """Bip critique température 80°C"""
        for _ in range(5):
            self._play_tone(2500, 150)
            time.sleep(0.08)
    
    def bip_demarrage(self):
        """Bip démarrage système"""
        self._play_tone(1000, 100)
        time.sleep(0.05)
        self._play_tone(1500, 100)
        time.sleep(0.05)
        self._play_tone(2000, 200)
    
    def bip_scan_termine(self):
        """Bip fin de scan"""
        self._play_tone(1500, 200)
        time.sleep(0.1)
        self._play_tone(2000, 300)
    
    def bip_erreur(self):
        """Bip erreur"""
        self._play_tone(400, 500)
    
    def bip_succes(self):
        """Bip succès"""
        self._play_tone(1000, 100)
        time.sleep(0.05)
        self._play_tone(1500, 100)
        time.sleep(0.05)
        self._play_tone(2000, 200)
    
    # ================================================================
    # MÉLODIES
    # ================================================================
    
    def melodie_startup(self):
        """Mélodie démarrage système"""
        notes = [
            (523, 150),  # Do
            (659, 150),  # Mi
            (784, 150),  # Sol
            (1047, 300)  # Do aigu
        ]
        
        for freq, duree in notes:
            self._play_tone(freq, duree)
            time.sleep(0.05)
    
    def melodie_shutdown(self):
        """Mélodie arrêt système"""
        notes = [
            (1047, 150),  # Do aigu
            (784, 150),   # Sol
            (659, 150),   # Mi
            (523, 300)    # Do
        ]
        
        for freq, duree in notes:
            self._play_tone(freq, duree)
            time.sleep(0.05)
    
    # ================================================================
    # NETTOYAGE
    # ================================================================
    
    def cleanup(self):
        """Nettoie GPIO"""
        if not self.simulation:
            if self.pwm_speaker:
                self.pwm_speaker.stop()
            GPIO.cleanup(self.PIN_SPEAKER)
            print("✅ GPIO audio nettoyé")


# Test
if __name__ == "__main__":
    print("\n🧪 TEST AUDIO PWM\n")
    
    audio = AudioManagerPWM(simulation=True)
    
    print("\n1. Test bips détection...")
    audio.set_volume(50)
    audio.bip_detection('EXCELLENTE')
    time.sleep(0.3)
    audio.bip_detection('MOYENNE')
    time.sleep(0.3)
    audio.bip_detection('FAIBLE')
    time.sleep(0.5)
    
    print("\n2. Test bip profondeur...")
    for prof in [30, 60, 90, 120]:
        print(f"   Profondeur {prof}cm...")
        audio.bip_profondeur(prof)
        time.sleep(0.3)
    
    print("\n3. Test alarmes température...")
    audio.bip_alerte_temperature()
    time.sleep(0.5)
    audio.bip_critique_temperature()
    time.sleep(0.5)
    
    print("\n4. Test mélodies...")
    audio.melodie_startup()
    time.sleep(0.5)
    audio.melodie_shutdown()
    
    print("\n5. Test volume...")
    for vol in [25, 50, 75, 100]:
        audio.set_volume(vol)
        audio.bip_succes()
        time.sleep(0.3)
    
    audio.cleanup()
    print("\n✅ Test terminé")
