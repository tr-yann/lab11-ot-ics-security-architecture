"""Deterministic OT zone/conduit design assurance checks.

This validates declared architecture metadata. It does not scan networks,
prove firewall behaviour, establish IEC 62443 conformity or replace a
site-specific safety and cybersecurity risk assessment.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Zone:
    zone_id: str
    name: str
    purdue_level: int
    target_security_level: int
    assessed_security_level: int | None = None
    safety_critical: bool = False

    def __post_init__(self) -> None:
        if not isinstance(self.zone_id, str) or not self.zone_id.strip():
            raise ValueError("zone_id is required")
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("name is required")
        if type(self.safety_critical) is not bool:
            raise ValueError("safety_critical must be boolean")
        if isinstance(self.purdue_level, bool) or not isinstance(self.purdue_level, int) or not 0 <= self.purdue_level <= 5:
            raise ValueError("purdue_level must be an integer from 0 to 5")
        if isinstance(self.target_security_level, bool) or not isinstance(self.target_security_level, int) or not 1 <= self.target_security_level <= 4:
            raise ValueError("target_security_level must be an integer from 1 to 4")
        if self.assessed_security_level is not None and (
            isinstance(self.assessed_security_level, bool)
            or not isinstance(self.assessed_security_level, int)
            or not 1 <= self.assessed_security_level <= 4
        ):
            raise ValueError("assessed_security_level must be None or an integer from 1 to 4")


@dataclass(frozen=True)
class Conduit:
    conduit_id: str
    source_zone: str
    destination_zone: str
    direction: Literal["unidirectional", "bidirectional"]
    protocol: str
    ports: tuple[int, ...]
    purpose: str
    owner: str
    approval_reference: str
    risk_assessment_reference: str
    monitoring_enabled: bool
    encrypted_in_transit: bool
    compensating_control_reference: str = ""
    safety_review_reference: str = ""

    def __post_init__(self) -> None:
        for field in (
            "conduit_id", "source_zone", "destination_zone", "protocol",
            "purpose", "owner", "approval_reference", "risk_assessment_reference",
        ):
            value = getattr(self, field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field} is required")
        if self.protocol.strip().lower() in {"*", "any", "all"}:
            raise ValueError("wildcard protocols are not permitted")
        if self.direction not in ("unidirectional", "bidirectional"):
            raise ValueError("direction must be unidirectional or bidirectional")
        if not self.ports:
            raise ValueError("at least one explicit destination port is required")
        if any(isinstance(port, bool) or not isinstance(port, int) or not 1 <= port <= 65535 for port in self.ports):
            raise ValueError("ports must be integers from 1 to 65535")
        if len(set(self.ports)) != len(self.ports):
            raise ValueError("ports must not contain duplicates")
        if type(self.monitoring_enabled) is not bool or type(self.encrypted_in_transit) is not bool:
            raise ValueError("monitoring_enabled and encrypted_in_transit must be boolean")


@dataclass(frozen=True)
class Finding:
    code: str
    severity: Literal["critical", "high", "medium"]
    conduit_id: str
    message: str


def assess_conduit_architecture(
    zones: tuple[Zone, ...], conduits: tuple[Conduit, ...]
) -> tuple[Finding, ...]:
    """Return deterministic design findings; no network activity is performed."""
    findings: list[Finding] = []
    zone_ids = [zone.zone_id for zone in zones]
    conduit_ids = [conduit.conduit_id for conduit in conduits]
    if len(zone_ids) != len(set(zone_ids)):
        raise ValueError("zone identifiers must be unique")
    if len(conduit_ids) != len(set(conduit_ids)):
        raise ValueError("conduit identifiers must be unique")
    zone_by_id = {zone.zone_id: zone for zone in zones}

    for zone in zones:
        if zone.assessed_security_level is not None and zone.assessed_security_level < zone.target_security_level:
            findings.append(Finding(
                "SL_A_BELOW_SL_T", "high", zone.zone_id,
                "Assessed security level is below the documented target; record treatment and reassessment.",
            ))

    for conduit in conduits:
        source = zone_by_id.get(conduit.source_zone)
        destination = zone_by_id.get(conduit.destination_zone)
        if source is None or destination is None:
            findings.append(Finding(
                "UNKNOWN_ZONE", "critical", conduit.conduit_id,
                "Conduit references a zone that is not defined in this architecture.",
            ))
            continue
        if source.zone_id == destination.zone_id:
            findings.append(Finding(
                "SELF_REFERENTIAL_CONDUIT", "high", conduit.conduit_id,
                "A conduit cannot connect a zone to itself; model intra-zone controls separately.",
            ))
        if abs(source.purdue_level - destination.purdue_level) > 1:
            findings.append(Finding(
                "NON_ADJACENT_LEVELS", "high", conduit.conduit_id,
                "Conduit crosses multiple Purdue levels; model and assess each intermediate zone and conduit explicitly.",
            ))
        if not conduit.monitoring_enabled:
            findings.append(Finding(
                "NO_CONDUIT_MONITORING", "high", conduit.conduit_id,
                "Conduit requires documented monitoring, alert ownership and review procedures.",
            ))
        if not conduit.encrypted_in_transit and not conduit.compensating_control_reference.strip():
            findings.append(Finding(
                "UNENCRYPTED_WITHOUT_COMPENSATION", "medium", conduit.conduit_id,
                "Unencrypted traffic requires a documented compensating control and explicit risk treatment.",
            ))
        if (source.safety_critical or destination.safety_critical) and not conduit.safety_review_reference.strip():
            findings.append(Finding(
                "SAFETY_REVIEW_MISSING", "critical", conduit.conduit_id,
                "A conduit touching a safety-critical zone requires a documented functional-safety review.",
            ))
        if conduit.direction == "bidirectional" and (
            source.purdue_level <= 1 or destination.purdue_level <= 1
        ) and not conduit.safety_review_reference.strip():
            findings.append(Finding(
                "BIDIRECTIONAL_CONTROL_PATH", "high", conduit.conduit_id,
                "Bidirectional connectivity involving Level 0/1 requires explicit safety and operational justification.",
            ))

    return tuple(findings)
