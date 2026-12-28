import pytest

from ot_conduit_assurance import Conduit, Zone, assess_conduit_architecture


def conduit(**updates):
    values = {
        "conduit_id": "C-IT-OT-01",
        "source_zone": "idmz",
        "destination_zone": "supervisory",
        "direction": "unidirectional",
        "protocol": "HTTPS",
        "ports": (443,),
        "purpose": "Brokered historian replication",
        "owner": "OT platform owner",
        "approval_reference": "CHG-2026-001",
        "risk_assessment_reference": "RA-OT-01",
        "monitoring_enabled": True,
        "encrypted_in_transit": True,
    }
    values.update(updates)
    return Conduit(**values)


def test_documented_adjacent_monitored_encrypted_conduit_has_no_findings():
    zones = (
        Zone("idmz", "Industrial DMZ", 3, 3, 3),
        Zone("supervisory", "Supervisory zone", 2, 3, 3),
    )
    assert assess_conduit_architecture(zones, (conduit(),)) == ()


def test_non_adjacent_path_requires_explicit_intermediate_zones():
    zones = (
        Zone("enterprise", "Enterprise IT", 5, 3),
        Zone("process", "Process control", 1, 4),
    )
    findings = assess_conduit_architecture(
        zones,
        (conduit(source_zone="enterprise", destination_zone="process"),),
    )
    assert "NON_ADJACENT_LEVELS" in {finding.code for finding in findings}


def test_safety_critical_bidirectional_path_requires_review():
    zones = (
        Zone("cell", "Cell area", 1, 4, safety_critical=True),
        Zone("supervisory", "Supervisory zone", 2, 3),
    )
    findings = assess_conduit_architecture(
        zones,
        (conduit(source_zone="supervisory", destination_zone="cell", direction="bidirectional"),),
    )
    codes = {finding.code for finding in findings}
    assert "SAFETY_REVIEW_MISSING" in codes
    assert "BIDIRECTIONAL_CONTROL_PATH" in codes


def test_unmonitored_and_unencrypted_conduit_is_flagged():
    zones = (Zone("idmz", "Industrial DMZ", 3, 3), Zone("hist", "Historian", 2, 2))
    findings = assess_conduit_architecture(
        zones,
        (conduit(destination_zone="hist", monitoring_enabled=False, encrypted_in_transit=False),),
    )
    codes = {finding.code for finding in findings}
    assert "NO_CONDUIT_MONITORING" in codes
    assert "UNENCRYPTED_WITHOUT_COMPENSATION" in codes


def test_security_level_gap_and_unknown_zone_are_reported():
    zones = (
        Zone("idmz", "Industrial DMZ", 3, 3, 1),
        Zone("hist", "Historian", 2, 2),
    )
    findings = assess_conduit_architecture(
        zones,
        (conduit(destination_zone="missing"),),
    )
    assert "SL_A_BELOW_SL_T" in {finding.code for finding in findings}
    assert "UNKNOWN_ZONE" in {finding.code for finding in findings}


def test_architecture_rejects_duplicate_ids_and_invalid_ports():
    zones = (Zone("idmz", "Industrial DMZ", 3, 3),)
    with pytest.raises(ValueError, match="zone identifiers"):
        assess_conduit_architecture(zones + zones, ())
    with pytest.raises(ValueError, match="ports"):
        conduit(ports=(0,))
    with pytest.raises(ValueError, match="unique"):
        assess_conduit_architecture(
            zones,
            (conduit(source_zone="idmz", destination_zone="idmz"), conduit(
                conduit_id="C-IT-OT-01", source_zone="idmz", destination_zone="idmz"
            )),
        )


def test_wildcard_protocol_and_non_boolean_safety_designation_are_rejected():
    with pytest.raises(ValueError, match="wildcard protocols"):
        conduit(protocol="any")
    with pytest.raises(ValueError, match="safety_critical must be boolean"):
        Zone("cell", "Cell area", 1, 4, safety_critical="yes")
