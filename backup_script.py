import datetime
import os
from netmiko import ConnectHandler

# Liste des équipements réseau à sauvegarder
devices = [
    {
        "device_type": "cisco_ios",
        "host": "192.168.1.1",
        "username": "admin",
        "password": "Password123!",
    },
    # Exemple pour Fortinet (à décommenter selon le besoin)
    # {
    #     'device_type': 'fortinet',
    #     'host': '192.168.1.254',
    #     'username': 'admin',
    #     'password': 'Password123!',
    # }
]

# Dossier de destination des sauvegardes
BACKUP_DIR = "./backups"
os.makedirs(BACKUP_DIR, exist_ok=True)


def backup_device_config(device):
    """Connexion SSH et extraction de la configuration courante."""
    try:
        print(f"Connexion à l'équipement {device['host']}...")
        net_connect = ConnectHandler(**device)

        # Commande pour extraire la configuration
        if "cisco" in device["device_type"]:
            output = net_connect.send_command("show running-config")
        elif "fortinet" in device["device_type"]:
            output = net_connect.send_command("show full-configuration")
        else:
            output = net_connect.send_command("show running-config")

        # Horodatage et création du fichier de sauvegarde
        date_str = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M")
        filename = f"{BACKUP_DIR}/{device['host']}_{date_str}.txt"

        with open(filename, "w") as f:
            f.write(output)

        print(f" Sauvegarde réussie pour {device['host']} -> {filename}")
        net_connect.disconnect()

    except Exception as e:
        print(f" Échec de la sauvegarde pour {device['host']}: {str(e)}")


if __name__ == "__main__":
    print("Début du processus d'automatisation des sauvegardes...")
    for dev in devices:
        backup_device_config(dev)
    print("Processus terminé.")
