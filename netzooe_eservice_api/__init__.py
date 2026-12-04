# Copyright 2026 Michael Hacker
# SPDX-License-Identifier: Apache-2.0
"""Netz OÖ eService API client."""

from netzooe_eservice_api.api import ConsumptionsProfilePod
from netzooe_eservice_api.api import NetzOOEeServiceAPI
from netzooe_eservice_api.constants import Branch
from netzooe_eservice_api.constants import ConsentStatus
from netzooe_eservice_api.constants import Dimension
from netzooe_eservice_api.constants import Granularity
from netzooe_eservice_api.constants import ProfileType
from netzooe_eservice_api.constants import ProfileValueStatus
from netzooe_eservice_api.constants import SnapStatus
from netzooe_eservice_api.constants import SynthProfile
from netzooe_eservice_api.constants import TrendType
from netzooe_eservice_api.error import APIError
from netzooe_eservice_api.error import AuthenticationError
from netzooe_eservice_api.error import InvalidJsonError
from netzooe_eservice_api.version import __version__

__all__ = [
    "APIError",
    "AuthenticationError",
    "Branch",
    "ConsentStatus",
    "ConsumptionsProfilePod",
    "Dimension",
    "Granularity",
    "InvalidJsonError",
    "NetzOOEeServiceAPI",
    "ProfileType",
    "ProfileValueStatus",
    "SnapStatus",
    "SynthProfile",
    "TrendType",
    "__version__",
]
