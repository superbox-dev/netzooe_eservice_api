# Copyright 2026 Michael Hacker
# SPDX-License-Identifier: Apache-2.0
"""Constants used by the Netz OÖ eService API."""

from enum import Enum
from typing import Final

ESERVICE_PORTAL: Final[str] = "https://eservice.netzooe.at"
ESERVICE_PORTAL_API: Final[str] = f"{ESERVICE_PORTAL}/service/v1.0"
# Page of the portal that Keycloak redirects to after the login, with the authorization code in the fragment.
ESERVICE_PORTAL_REDIRECT_URI: Final[str] = f"{ESERVICE_PORTAL}/app/portal/dashboard"

# Keycloak server of the portal login (OpenID Connect, authorization code flow with PKCE).
KEYCLOAK_URL: Final[str] = "https://login.netzooe.at"
KEYCLOAK_CLIENT_ID: Final[str] = "e-portal"
KEYCLOAK_OIDC_URL: Final[str] = f"{KEYCLOAK_URL}/realms/ng/protocol/openid-connect"

# Seconds until a request to the portal times out.
API_DEFAULT_TIMEOUT: Final[int] = 30

COMMON_HEADERS: Final[dict[str, str]] = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json, text/plain, */*",
    "client-id": "netzonline",
}


class ConsentStatus(Enum):
    """Status of a data sharing consent, used by `NetzOOEeServiceAPI.consents()`."""

    REQUESTED = "REQUESTED"
    QR_CODE_SENT = "QR_CODE_SENT"
    ACTIVE = "ACTIVE"
    ACTIVE_UNCHANGEABLE = "ACTIVE_UNCHANGEABLE"
    TIMEOUT = "TIMEOUT"
    REVOKED = "REVOKED"
    CONCLUDED = "CONCLUDED"


class Branch(Enum):
    """Branch, used by `NetzOOEeServiceAPI.consumptions_profiles()`."""

    ELECTRICITY = "STROM"
    GAS = "GAS"


class SynthProfile(Enum):
    """Type of a synthetic load profile, field `synthProfile` of `NetzOOEeServiceAPI.dashboard_pod_detail()`."""

    HOUSEHOLD = "Haushalt"
    PHOTOVOLTAICS = "Photovoltaik"


class SnapStatus(Enum):
    """SNAP status (summer low energy price), field `snapStatus` of `NetzOOEeServiceAPI.dashboard_pod_detail()`."""

    ACTIVE = "ACTIVE"
    ACTIVATION_POSSIBLE = "ACTIVATION_POSSIBLE"
    ACTIVATION_IN_PROGRESS = "ACTIVATION_IN_PROGRESS"
    ACTIVATION_IMPOSSIBLE = "ACTIVATION_IMPOSSIBLE"
    HIDE = "HIDE"


class TrendType(Enum):
    """Type of a consumption trend, field `type` of `trends` of `NetzOOEeServiceAPI.dashboard_pod_detail()`."""

    # The last 30 days.
    DAILY = "DAILY"
    YEARLY = "YEARLY"


class Dimension(Enum):
    """Measurement dimension, used by `NetzOOEeServiceAPI.consumptions_profile_active()`."""

    ENERGY = "ENERGY"
    POWER = "POWER"
    VOLUME = "VOLUME"


class Granularity(Enum):
    """Granularity of the measured values, used by `ConsumptionsProfilePod`."""

    QUARTER_OF_AN_HOUR = "QUARTER_OF_AN_HOUR"
    HOUR = "HOUR"
    DAY = "DAY"
    MONTH = "MONTH"
    YEAR = "YEAR"


class ProfileType(Enum):
    """Type of a consumption profile, used by `ConsumptionsProfilePod`."""

    ACTIVE_CURRENT = "ACTIVE_CURRENT"
    REACTIVE_CURRENT = "REACTIVE_CURRENT"
    JOINT_GENERATING_PLANT_PRODUCTION = "JOINT_GENERATING_PLANT_PRODUCTION"
    JOINT_GENERATING_PLANT_CONSUMATION = "JOINT_GENERATING_PLANT_CONSUMATION"
    JOINT_GENERATING_PLANT_PARTICIPATION = "JOINT_GENERATING_PLANT_PARTICIPATION"
    JOINT_GENERATING_PLANT_GENERATION = "JOINT_GENERATING_PLANT_GENERATION"
    JOINT_GENERATING_PLANT_GENERATION_RENEWABLE = "JOINT_GENERATING_PLANT_GENERATION_RENEWABLE"
    COMPARISON = "COMPARISON"
    GAS_IN_KWH = "GAS_IN_KWH"
    GAS_IN_CUBIC_METERS = "GAS_IN_CUBIC_METERS"
    ENERGY_COMMUNITY_OWN_COVERAGE = "ENERGY_COMMUNITY_OWN_COVERAGE"
    ENERGY_COMMUNITY_OWN_COVERAGE_TOTAL = "ENERGY_COMMUNITY_OWN_COVERAGE_TOTAL"
    ENERGY_COMMUNITY_REMAINING_GRID_USAGE = "ENERGY_COMMUNITY_REMAINING_GRID_USAGE"
    ENERGY_COMMUNITY_CONSUMPTION_PER_CONTRIBUTION_FACTOR = "ENERGY_COMMUNITY_CONSUMPTION_PER_CONTRIBUTION_FACTOR"
    ENERGY_COMMUNITY_REMAINING_GRID_USAGE_PER_CONTRIBUTION_FACTOR = (
        "ENERGY_COMMUNITY_REMAINING_GRID_USAGE_PER_CONTRIBUTION_FACTOR"
    )
    ENERGY_COMMUNITY_OVER_COVERAGE = "ENERGY_COMMUNITY_OVER_COVERAGE"
    ENERGY_COMMUNITY_GENERATION_PER_CONTRIBUTION_FACTOR = "ENERGY_COMMUNITY_GENERATION_PER_CONTRIBUTION_FACTOR"
    ENERGY_COMMUNITY_OVER_COVERAGE_PER_CONTRIBUTION_FACTOR = "ENERGY_COMMUNITY_OVER_COVERAGE_PER_CONTRIBUTION_FACTOR"
    ENERGY_COMMUNITY_ALLOCATED_PLANT_PRODUCTION = "ENERGY_COMMUNITY_ALLOCATED_PLANT_PRODUCTION"


class ProfileValueStatus(Enum):
    """Status of a value, field `status` of `profileValues` of `NetzOOEeServiceAPI.consumptions_profile_active()`."""

    VALID = "VALID"
    CALCULATED = "CALCULATED"
    STATUS_98 = "STATUS_98"
    # Not complete yet, e.g. the energy community share of the last day.
    MISSING = "MISSING"
