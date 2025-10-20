from .telemetry_client import Telemetry

def check_failsafe(t: Telemetry) -> str | None:
    if t.health.battery_pct < 15.0:
        return "FAILSAFE_LOW_BATT"
    if not t.health.gps_fix and t.health.link_quality < 0.2:
        return "FAILSAFE_NAV_LOSS"
    return None
