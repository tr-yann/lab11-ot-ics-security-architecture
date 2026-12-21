[Read in English](retrospective_en.md) | Version Française

# Retour d'Expérience : Lab 11

## Ce qui a bien fonctionné
- **Le Modèle Purdue :** Il fournit un moyen simple et visuel d'expliquer au Directeur de l'Usine pourquoi connecter le serveur SCADA directement au réseau d'emails de l'entreprise est une très mauvaise idée.
- **L'État d'Esprit OT vs IT :** Rédiger le playbook de réponse aux incidents a forcé un changement complet de priorités. En IT, vous débranchez le câble. En OT, vous communiquez avec l'ingénieur de l'usine avant de toucher un câble, car le débrancher pourrait arrêter une pompe de refroidissement.

## Ce que je ferais différemment
- **Analyse protocolaire en laboratoire isolé :** J’ajouterais un exercice Wireshark contrôlé utilisant du trafic Modbus synthétique entre des points de terminaison virtuels isolés. L’exercice devrait identifier les champs observables dans la variante et la configuration étudiées. Il ne doit pas être exécuté sur un réseau d’usine en production ni servir à conclure que tous les segments OT présentent la même exposition.
- **Sécurité Physique :** J'inclurais une section sur la sécurité physique (ex: verrouiller les armoires serveurs dans l'usine). En OT, une clé USB branchée sur un PLC est souvent une menace plus importante qu'un hacker à distance.

## Risques Résiduels
- Le PLC virtuel dans Docker ne reproduit ni les contraintes temporelles et matérielles, ni les comportements propres aux fournisseurs, ni les exigences de sûreté d’un contrôleur physique. Toute démonstration protocolaire est limitée à la topologie de laboratoire isolée et aux versions logicielles documentées avec l’exercice.
- La conformité IEC 62443 nécessite un inventaire complet des actifs et un schéma réseau de l'usine physique, ce qui est souvent absent dans les usines plus anciennes.

## Note sur les preuves et l'interprétation

Le PLC virtuel et l'exercice Docker démontrent uniquement certains concepts d'architecture et de confinement. Ils ne reproduisent ni la sûreté, ni les contraintes temporelles et fournisseurs, ni les modes de défaillance d'un procédé industriel physique. Ne pas demander aux opérateurs de passer les équipements en mode manuel ou de déconnecter des segments réseau sans procédures propres au site et approbation des responsables OT et sécurité des procédés.
