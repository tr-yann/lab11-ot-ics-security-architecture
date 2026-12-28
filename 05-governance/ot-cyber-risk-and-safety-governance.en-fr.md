# OT cyber risk and safety governance

**Status:** Illustrative governance work product for a fictional manufacturing environment. It is not an approved plant procedure or a live operational design.

## Governing principle
Safety and process integrity take precedence over cyber containment actions that could create unsafe states or uncontrolled production impacts. Cybersecurity decisions affecting control systems must be coordinated with authorised operations and safety personnel.

## OT change and access decision matrix
| Activity | Required coordination | Minimum evidence |
|---|---|---|
| Remote vendor access | OT service owner, plant operations, security; time-bound approval | Named user, approved purpose, access window, monitored session, revocation |
| Firewall / segmentation change | OT network owner and process owner | Tested rule rationale, dependency review, rollback and maintenance window |
| PLC / controller change | Control engineer and operations authority | Change record, validated backup, test plan, recovery path, sign-off |
| Vulnerability mitigation | Asset owner, engineering, safety and security | Exposure assessment, operational impact, compensating controls, validation |
| Incident containment | Incident lead with plant operations and safety authority | Safety impact assessment, authorised action, communications and decision log |

## Risk assessment dimensions
Assess consequence to people and environment, process safety, product quality, availability, equipment integrity, environmental compliance, recovery time, remote connectivity, system exposure, vendor dependency and the ability to operate safely in a degraded mode.

## Cryptographic lifecycle and supplier readiness

Include cryptographic dependencies in the OT asset and supplier inventory: controller and engineering-workstation firmware signing, remote-access gateways, VPNs, certificates, PKI, HSMs, secure boot and vendor maintenance channels. Record algorithm and protocol dependencies, hardware/firmware upgrade constraints, support lifecycle, vendor roadmap, safety and availability impact, compensating controls, replacement options, accountable owner and review date. Prioritise critical and long-lived equipment, and require cryptographic agility and post-quantum readiness evidence in procurement and lifecycle decisions. Do not apply a cryptographic or firmware change to a live process without vendor validation, engineering review, safety assessment, approved change control and a tested recovery path.

## Minimum governance artefacts
- OT asset and service inventory with criticality, owner, zone/conduit and lifecycle state.
- Approved remote-access register and periodic access recertification.
- OT change register including emergency changes and post-implementation review.
- Segmentation rule register with business/engineering justification.
- Backup and restoration evidence for controllers and engineering workstations.
- Incident escalation contacts and safe-state / manual-operation assumptions validated by plant engineering.
- Risk exception register with operational owner, compensating controls and expiry.

## Performance and assurance indicators
- Critical OT assets with verified owner and current configuration baseline.
- Remote vendor sessions approved, monitored and reviewed.
- Emergency changes receiving retrospective review within the defined period.
- Critical backups with successful restoration tests.
- Open high-risk findings by zone and age.
- Exercises completed with operations, engineering, safety and security participation.

## Incident decision sequence
1. Establish facts and affected process without disrupting evidence.
2. Notify plant operations and safety authority.
3. Determine whether the proposed action could affect safe operation or product integrity.
4. Select containment jointly with authorised operations and engineering personnel.
5. Record approvals, assumptions, communications and recovery criteria.
6. Validate process stability before restoring connectivity or normal operation.

## Assurance questions
- Are IT/OT boundaries and conduits documented and periodically reviewed?
- Is every remote path justified, approved, monitored and revocable?
- Are security changes tested in a representative environment where feasible?
- Are backups recoverable, not merely present?
- Are incident playbooks aligned with process hazards and plant authority?

## Safety boundary
Never execute disruptive tests, scans, isolation, controller changes or containment actions on a live industrial environment based solely on this training material. Obtain site authorisation, engineering review, safety assessment and a tested recovery plan.


---

# Gouvernance du risque cyber OT et de la sûreté industrielle

**Statut :** livrable illustratif de gouvernance pour un environnement industriel fictif. Il ne constitue ni une procédure d'usine approuvée ni une conception opérationnelle en production.

## Principe directeur
La sûreté des personnes et l'intégrité des procédés priment sur toute action de confinement cyber susceptible de créer un état dangereux ou un impact incontrôlé sur la production. Les décisions de cybersécurité touchant les systèmes de contrôle doivent être coordonnées avec les responsables habilités de l'exploitation et de la sûreté.

## Matrice de décision pour les changements et accès OT
| Activité | Coordination requise | Preuve minimale |
|---|---|---|
| Accès distant fournisseur | Propriétaire du service OT, exploitation, sécurité ; approbation limitée dans le temps | Utilisateur nommé, motif approuvé, fenêtre d'accès, session surveillée, révocation |
| Changement pare-feu / segmentation | Responsable réseau OT et propriétaire du procédé | Justification des règles, revue des dépendances, retour arrière et fenêtre de maintenance |
| Changement PLC / contrôleur | Ingénieur contrôle-commande et autorité d'exploitation | Demande de changement, sauvegarde validée, plan de test, voie de reprise, validation |
| Mesure de réduction d'une vulnérabilité | Propriétaire de l'actif, ingénierie, sûreté et sécurité | Évaluation de l'exposition, impact opérationnel, mesures compensatoires, validation |
| Confinement d'un incident | Responsable incident avec exploitation et autorité de sûreté | Évaluation d'impact sur la sûreté, action autorisée, communications et journal de décision |

## Dimensions de l'évaluation des risques
Évaluer les conséquences pour les personnes et l'environnement, la sécurité des procédés, la qualité des produits, la disponibilité, l'intégrité des équipements, la conformité environnementale, le délai de reprise, la connectivité distante, l'exposition des systèmes, la dépendance fournisseur et la capacité à fonctionner en mode dégradé sûr.

## Documents minimaux de gouvernance
- Inventaire des actifs et services OT avec criticité, propriétaire, zone/conduit et état du cycle de vie.
- Registre des accès distants approuvés et recertification périodique.
- Registre des changements OT incluant les urgences et leur revue a posteriori.
- Registre des règles de segmentation avec justification métier/ingénierie.
- Preuves de sauvegarde et restauration des contrôleurs et postes d'ingénierie.
- Contacts d'escalade incident et hypothèses d'état sûr / fonctionnement manuel validées par l'ingénierie du site.
- Registre des dérogations avec propriétaire opérationnel, mesures compensatoires et échéance.

## Indicateurs de performance et d'assurance
- Actifs OT critiques disposant d'un propriétaire vérifié et d'une configuration de référence à jour.
- Sessions fournisseurs distantes approuvées, surveillées et revues.
- Changements d'urgence ayant fait l'objet d'une revue rétrospective dans le délai défini.
- Sauvegardes critiques ayant réussi un test de restauration.
- Constats à haut risque ouverts par zone et ancienneté.
- Exercices réalisés avec la participation de l'exploitation, de l'ingénierie, de la sûreté et de la sécurité.

## Séquence de décision en cas d'incident
1. Établir les faits et le procédé affecté sans détruire les preuves.
2. Informer l'exploitation du site et l'autorité de sûreté.
3. Déterminer si l'action envisagée peut affecter la sécurité du procédé ou l'intégrité du produit.
4. Choisir conjointement le confinement avec les personnels habilités de l'exploitation et de l'ingénierie.
5. Consigner approbations, hypothèses, communications et critères de reprise.
6. Valider la stabilité du procédé avant de rétablir la connectivité ou le fonctionnement normal.

## Questions d'assurance
- Les frontières IT/OT et les conduits sont-ils documentés et revus périodiquement ?
- Chaque accès distant est-il justifié, approuvé, surveillé et révocable ?
- Les changements de sécurité sont-ils testés dans un environnement représentatif lorsque cela est possible ?
- Les sauvegardes sont-elles restaurables, et pas seulement présentes ?
- Les procédures incident sont-elles alignées sur les dangers des procédés et les autorités du site ?

## Limite de sûreté
Ne jamais exécuter de tests perturbateurs, scans, isolations, changements de contrôleurs ou actions de confinement sur un environnement industriel réel sur la seule base de ce support de formation. Obtenir l'autorisation du site, la revue ingénierie, l'évaluation de sûreté et un plan de reprise testé.
