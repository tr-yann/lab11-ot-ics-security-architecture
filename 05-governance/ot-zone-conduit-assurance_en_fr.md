# OT zone and conduit design assurance / Assurance de conception des zones et conduits OT

## Purpose / Objectif

This deterministic policy checker reviews declared OT zones and conduits against explicit design assurance rules. It is intended for architecture review, design authority challenge and change-control evidence. It performs no network discovery, packet inspection, firewall configuration or control-system interaction.

Ce vérificateur déterministe examine les zones et conduits OT déclarés au regard de règles explicites d'assurance de conception. Il est destiné à la revue d'architecture, à la validation par l'autorité de conception et aux preuves de gestion des changements. Il n'effectue aucune découverte réseau, inspection de paquets, configuration de pare-feu ou interaction avec les systèmes de contrôle.

## Design inputs / Entrées de conception

Each zone records an identifier, Purdue level, target security level (SL-T), optional assessed security level (SL-A) and safety-critical designation. Each conduit records source and destination zones, direction, explicit protocol and destination ports, purpose, accountable owner, change approval, risk-assessment reference, monitoring, encryption and any compensating or safety review references.

Chaque zone consigne un identifiant, un niveau Purdue, un niveau de sécurité cible (SL-T), un niveau de sécurité évalué facultatif (SL-A) et son caractère critique pour la sécurité fonctionnelle. Chaque conduit consigne les zones source et destination, le sens, le protocole et les ports de destination explicites, la finalité, le responsable, l'approbation du changement, la référence d'analyse de risques, la supervision, le chiffrement et les références de mesures compensatoires ou de revue de sécurité fonctionnelle.

## Assurance rules / Règles d'assurance

- Reject duplicate zone and conduit identifiers.
- Report undefined zone references.
- Flag conduits that cross multiple Purdue levels without explicit intermediate zones and conduits.
- Require monitoring and accountable operational ownership.
- Require documented compensating treatment where transport encryption is unavailable.
- Require functional-safety review references for conduits touching safety-critical zones.
- Flag bidirectional connectivity involving Purdue Levels 0 or 1 without a documented safety review.
- Report assessed security level below the stated target.

- Rejeter les identifiants de zones et conduits dupliqués.
- Signaler les références à des zones non définies.
- Signaler les conduits traversant plusieurs niveaux Purdue sans zones et conduits intermédiaires explicitement modélisés.
- Exiger une supervision et un responsable opérationnel.
- Exiger une mesure compensatoire documentée lorsque le chiffrement du transport est indisponible.
- Exiger une référence de revue de sécurité fonctionnelle pour les conduits touchant des zones critiques.
- Signaler les connexions bidirectionnelles impliquant les niveaux Purdue 0 ou 1 sans revue de sécurité documentée.
- Signaler un niveau de sécurité évalué inférieur à la cible déclarée.

## Interpretation and limitations / Interprétation et limites

Findings are design-review prompts, not automatic declarations of nonconformity. Purdue levels are a useful architectural abstraction and must not be treated as a universal topology. IEC 62443 security levels require system-specific context, threat assumptions and risk assessment. SL-A values supplied to this tool are asserted inputs, not independently measured results. A clean result does not prove that network rules are implemented or effective.

Les constats sont des points d'attention pour la revue de conception, et non des déclarations automatiques de non-conformité. Les niveaux Purdue constituent une abstraction architecturale utile et ne doivent pas être considérés comme une topologie universelle. Les niveaux de sécurité IEC 62443 nécessitent un contexte propre au système, des hypothèses de menace et une analyse de risques. Les valeurs SL-A fournies à l'outil sont des entrées déclaratives, et non des résultats mesurés indépendamment. Un résultat sans constat ne prouve pas que les règles réseau sont déployées ou efficaces.

Before implementation, validate the architecture with process engineering, control-system owners, OT operations, cybersecurity and functional-safety specialists. Changes must follow the site's management-of-change process and must never be tested against a live plant without explicit authorisation and an approved safety plan.

Avant toute mise en œuvre, valider l'architecture avec l'ingénierie des procédés, les responsables des systèmes de contrôle, les opérations OT, la cybersécurité et les spécialistes de sécurité fonctionnelle. Les changements doivent suivre le processus de gestion des modifications du site et ne doivent jamais être testés sur une installation réelle sans autorisation explicite et plan de sécurité approuvé.
