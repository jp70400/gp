"""
═══════════════════════════════════════════════════════════════════════
    MONITORING TEMPÉRATURE - SYSTÈME GPR
═══════════════════════════════════════════════════════════════════════
    
    - 3 capteurs : DS18B20 (TX/RX) + BMP580 (Boîtier)
    - Alarme à 70°C avec indication module
    - Arrêt automatique à 80°C
    - Thread monitoring en arrière-plan
    
═══════════════════════════════════════════════════════════════════════
"""

import threading
import time
from PyQt5.QtCore import QObject, pyqtSignal
from capteurs_temperature import DS18B20
from capteurs_environnement import BMP580
import config

class MonitoringTemperature(QObject):
    """
    Gestionnaire de monitoring température avec alarmes
    """
    
    # Signaux pour l'interface
    temperature_update = pyqtSignal(dict)  # {tx, rx, boitier}
    alerte_70 = pyqtSignal(str, float)     # (module, temperature)
    critique_80 = pyqtSignal(str, float)    # (module, temperature)
    
    def __init__(self, simulation=False):
        super().__init__()
        
        print("\n" + "="*70)
        print("🌡️ INITIALISATION MONITORING TEMPÉRATURE")
        print("="*70)
        
        self.simulation = simulation
        
        # Capteurs température
        self.temp_tx = DS18B20(simulation=simulation)   # HackRF TX
        self.temp_rx = DS18B20(simulation=simulation)   # HackRF RX
        self.temp_boitier = BMP580(simulation=simulation)  # Boîtier
        
        # Températures actuelles
        self.temperatures = {
            'tx': 0.0,
            'rx': 0.0,
            'boitier': 0.0
        }
        
        # États alarmes
        self.alerte_70_active = {
            'tx': False,
            'rx': False,
            'boitier': False
        }
        
        self.critique_80_active = {
            'tx': False,
            'rx': False,
            'boitier': False
        }
        
        # Thread monitoring
        self.actif = False
        self.thread = None
        
        # Callback arrêt d'urgence
        self.callback_arret_urgence = None
        
        print("="*70)
        print("✅ MONITORING TEMPÉRATURE PRÊT")
        print("="*70)
    
    def demarrer(self):
        """Démarre monitoring en arrière-plan"""
        if not self.actif:
            self.actif = True
            self.thread = threading.Thread(target=self._boucle_monitoring, daemon=True)
            self.thread.start()
            print("▶️ Monitoring température démarré")
    
    def arreter(self):
        """Arrête monitoring"""
        self.actif = False
        if self.thread:
            self.thread.join(timeout=2)
        print("⏹️ Monitoring température arrêté")
    
    def set_callback_arret_urgence(self, callback):
        """Définit callback pour arrêt d'urgence à 80°C"""
        self.callback_arret_urgence = callback
    
    def _boucle_monitoring(self):
        """Boucle de monitoring (thread)"""
        while self.actif:
            try:
                # Lecture températures
                temp_tx = self.temp_tx.lire_temperature()
                temp_rx = self.temp_rx.lire_temperature()
                temp_boitier = self.temp_boitier.lire_temperature()
                
                # Stocke
                if temp_tx is not None:
                    self.temperatures['tx'] = temp_tx
                if temp_rx is not None:
                    self.temperatures['rx'] = temp_rx
                if temp_boitier is not None:
                    self.temperatures['boitier'] = temp_boitier
                
                # Émet signal mise à jour
                self.temperature_update.emit(self.temperatures.copy())
                
                # Vérification alarmes
                self._verifier_alarmes('tx', temp_tx)
                self._verifier_alarmes('rx', temp_rx)
                self._verifier_alarmes('boitier', temp_boitier)
                
            except Exception as e:
                print(f"⚠️ Erreur monitoring température : {e}")
            
            # Attend 2 secondes
            time.sleep(2)
    
    def _verifier_alarmes(self, module, temperature):
        """Vérifie alarmes pour un module"""
        if temperature is None:
            return
        
        # 🔴 CRITIQUE 80°C - ARRÊT D'URGENCE
        if temperature >= 80.0:
            if not self.critique_80_active[module]:
                self.critique_80_active[module] = True
                print(f"\n🚨 CRITIQUE ! {module.upper()} : {temperature:.1f}°C")
                print(f"🛑 ARRÊT D'URGENCE DÉCLENCHÉ")
                
                # Émet signal critique
                self.critique_80.emit(module, temperature)
                
                # Callback arrêt d'urgence
                if self.callback_arret_urgence:
                    self.callback_arret_urgence(module, temperature)
        
        # 🟡 ALERTE 70°C
        elif temperature >= 70.0:
            if not self.alerte_70_active[module]:
                self.alerte_70_active[module] = True
                print(f"\n⚠️ ALERTE ! {module.upper()} : {temperature:.1f}°C")
                
                # Émet signal alerte
                self.alerte_70.emit(module, temperature)
        
        # ✅ Température normale - réinitialise alarmes
        else:
            if self.alerte_70_active[module] or self.critique_80_active[module]:
                print(f"✅ {module.upper()} revenu à température normale : {temperature:.1f}°C")
                self.alerte_70_active[module] = False
                self.critique_80_active[module] = False
    
    def get_temperatures(self):
        """Retourne températures actuelles"""
        return self.temperatures.copy()
    
    def get_temperature(self, module):
        """Retourne température d'un module spécifique"""
        return self.temperatures.get(module, 0.0)
    
    def est_alerte_active(self):
        """Vérifie si une alerte est active"""
        return any(self.alerte_70_active.values()) or any(self.critique_80_active.values())
    
    def get_module_plus_chaud(self):
        """Retourne le module le plus chaud"""
        max_temp = max(self.temperatures.values())
        for module, temp in self.temperatures.items():
            if temp == max_temp:
                return module, temp
        return None, 0.0


# Test
if __name__ == "__main__":
    print("\n🧪 TEST MONITORING TEMPÉRATURE\n")
    
    from PyQt5.QtWidgets import QApplication
    import sys
    
    app = QApplication(sys.argv)
    
    monitor = MonitoringTemperature(simulation=True)
    
    # Callback arrêt d'urgence
    def arret_urgence(module, temp):
        print(f"\n🛑 CALLBACK ARRÊT D'URGENCE : {module} à {temp}°C")
    
    monitor.set_callback_arret_urgence(arret_urgence)
    
    # Callback mise à jour
    def afficher_temp(temps):
        print(f"\r🌡️ TX:{temps['tx']:.1f}°C | RX:{temps['rx']:.1f}°C | Boîtier:{temps['boitier']:.1f}°C", end='', flush=True)
    
    monitor.temperature_update.connect(afficher_temp)
    
    # Callback alarmes
    def alerte(module, temp):
        print(f"\n⚠️ ALERTE 70°C : {module} = {temp:.1f}°C")
    
    def critique(module, temp):
        print(f"\n🚨 CRITIQUE 80°C : {module} = {temp:.1f}°C")
    
    monitor.alerte_70.connect(alerte)
    monitor.critique_80.connect(critique)
    
    monitor.demarrer()
    
    print("📊 Monitoring en cours pendant 30 secondes...\n")
    time.sleep(30)
    
    monitor.arreter()
    print("\n\n✅ Test terminé")
