# Network Config Backup Automation (Python & Netmiko)

Ce projet fournit une solution automatisée en Python pour sauvegarder régulièrement la configuration d'équipements réseau (commutateurs, routeurs, pare-feu Cisco, Fortinet, etc.) via SSH.

##  Fonctionnalités
- Connexion SSH sécurisée multi-constructeurs grâce à la bibliothèque **Netmiko**.
- Horodatage automatique des fichiers de sauvegarde (`.txt`).
- Organisation automatique des sauvegardes dans un répertoire dédié.
- Gestion fluide des erreurs de connexion.

##  Installation & Utilisation

1. **Cloner le dépôt :**
   ```bash
   git clone [https://github.com/30juniortelecom/network-config-backup.git](https://github.com/30juniortelecom/network-config-backup.git)
   cd network-config-backup
