[🇬🇧 Read in English](ot-incident-response_en.md) | 🇫🇷 Version Française

# Playbook de Réponse aux Incidents OT

## 1. L'État d'Esprit OT vs IT
Dans une attaque par rançongiciel IT, le playbook standard consiste à déconnecter les machines infectées du réseau pour éviter la propagation. 
Dans un environnement OT, **vous ne pouvez pas sput in place débrancher une machine en marche.** Cela pourrait provoquer une explosion physique, détruire des équipements ou blesser un opérateur. La sécurité (humaine et environnementale) passe toujours avant la sécurité des données.

## 2. Le Scénario
Une note de rançon apparaît sur l'IHM (Interface Homme-Machine) du SCADA de l'usine. Les attaquants prétendent avoir verrouillé les stations d'ingénierie et menacent d'arrêter la ligne de production.

## 3. Phases de Réponse

### Phase 1 : Sécurité et Triage (15 Premières Minutes)
1. **Ne pas éteindre :** Ne pas couper les PLC ou les serveurs SCADA. Cela pourrait laisser les actionneurs dans un état dangereux.
2. **Passer en mode manuel :** Demander aux opérateurs de l'usine de passer les machines en **Mode Manuel** (en utilisant les boutons/leviers physiques) pour assurer la sécurité. 
3. **Isoler la frontière IT-OT :** Déconnecter immédiatement la DMZ Industrielle du réseau IT de l'entreprise pour empêcher le rançongiciel de se propager à d'autres usines.

### Phase 2 : Confinement (2 Premières Heures)
1. **Segmentation Réseau :** Si le rançongiciel se propage dans le réseau OT, déconnecter les commutateurs réseau compromis (Niveau 2 et 3) des PLC de Niveau 1. 
2. **Utiliser des Médias Portables :** Si vous devez transférer des données pour les forensics, utilisez des clés USB fraîchement formatées. Ne connectez pas un ordinateur portable infecté au réseau OT.

### Phase 3 : Éradication et Rétablissement (Heures 4+)
1. **Reconstruire à partir de zéro :** Ne tentez pas de "nettoyer" une station de travail OT infectée. Effacez-la et reconstruisez-la à partir d'une image saine.
2. **Valider les Sauvegardes :** Restaurez les configurations SCADA à partir des sauvegardes hors ligne et immuables. Vérifiez l'intégrité du firmware du PLC avant de reconnecter.
3. **Redémarrage Contrôlé :** Travaillez avec les ingénieurs de l'usine pour remettre les systèmes en ligne progressivement. Testez une machine à la fois avant de redémarrer la ligne de production complète.

### Phase 4 : Déclaration
1. **Déclaration NIS2 :** Parce qu'il s'agit d'une entité essentielle, signalez l'incident à l'autorité nationale (ANSSI) dans les délais requis.
2. **Autorités Réglementaires :** Si la sécurité environnementale a été compromise, informez l'agence environnementale locale.
