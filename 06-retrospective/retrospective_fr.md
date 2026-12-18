[Read in English](retrospective_en.md) | Version Française

# Retour d'Expérience : Lab 11

## Ce qui a bien fonctionné
- **Le Modèle Purdue :** Il fournit un moyen simple et visuel d'expliquer au Directeur de l'Usine pourquoi connecter le serveur SCADA directement au réseau d'emails de l'entreprise est une très mauvaise idée.
- **L'État d'Esprit OT vs IT :** Rédiger le playbook de réponse aux incidents a forcé un changement complet de priorités. En IT, vous débranchez le câble. En OT, vous communiquez avec l'ingénieur de l'usine avant de toucher un câble, car le débrancher pourrait arrêter une pompe de refroidissement.

## Ce que je ferais différemment
- **Analyse de Protocole Pratique :** J'ajouterais une section où nous utilisons Wireshark pour capturer le trafic Modbus et montrer qu'il n'est pas chiffré. Cela prouverait à un CTO que n'importe qui sur le réseau OT peut lire les commandes du PLC.
- **Sécurité Physique :** J'inclurais une section sur la sécurité physique (ex: verrouiller les armoires serveurs dans l'usine). En OT, une clé USB branchée sur un PLC est souvent une menace plus importante qu'un hacker à distance.

## Risques Résiduels
- Le PLC virtuel dans Docker n'a pas la même latence réelle ou les mêmes contraintes matérielles qu'un PLC physique Siemens ou Rockwell.
- La conformité IEC 62443 nécessite un inventaire complet des actifs et un schéma réseau de l'usine physique, ce qui est souvent absent dans les usines plus anciennes.

## Note sur les preuves et l'interprétation

Le PLC virtuel et l'exercice Docker démontrent uniquement certains concepts d'architecture et de confinement. Ils ne reproduisent ni la sûreté, ni les contraintes temporelles et fournisseurs, ni les modes de défaillance d'un procédé industriel physique. Ne pas demander aux opérateurs de passer les équipements en mode manuel ou de déconnecter des segments réseau sans procédures propres au site et approbation des responsables OT et sécurité des procédés.
