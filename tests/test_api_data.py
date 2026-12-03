# Copyright 2026 Michael Hacker
# SPDX-License-Identifier: Apache-2.0

"""Test data for `test_api.py`."""

import re
from collections.abc import Mapping
from typing import Final

from netzooe_eservice_api.api import Pod
from netzooe_eservice_api.constants import Granularity
from netzooe_eservice_api.constants import ProfileType

MOCK_USERNAME: Final[str] = "test"
MOCK_CREDENTIAL: Final[str] = "test"
MOCK_XSRF: Final[str] = "mocked-token-value"
MOCK_NEW_XSRF: Final[str] = "mocked-new-token-value"
MOCK_OUTSIDE_XSRF: Final[str] = "mocked-outside-token-value"
MOCK_UNKNOWN_STATUS: Final[int] = 520

# Value of every `secrets.token_urlsafe()` call, i.e. the code verifier of the login.
MOCK_RANDOM: Final[str] = "mocked-random"
MOCK_CODE: Final[str] = "mocked-code"
MOCK_ACCESS: Final[str] = "mocked-access-token"

MOCK_AUTH_URL: Final[re.Pattern[str]] = re.compile(
    r"^https://login\.netzooe\.at/realms/ng/protocol/openid-connect/auth\?"
)
MOCK_LOGIN_URL: Final[str] = "https://login.netzooe.at/realms/ng/login-actions/authenticate?session_code=mocked"
MOCK_GRANT_URL: Final[str] = "https://login.netzooe.at/realms/ng/protocol/openid-connect/token"
MOCK_KEYCLOAK_URL: Final[str] = "https://login.netzooe.at/realms/ng"
MOCK_CALLBACK_URL: Final[str] = (
    f"https://eservice.netzooe.at/app/portal/dashboard#session_state=mocked&code={MOCK_CODE}"
)


# Pages of the login server with the context of its Keycloak theme, the URL escaped like in its JSON.
MOCK_LOGIN_PAGE: Final[str] = (
    '<html><script>const kcContext = {"url": {"loginAction": '
    '"https:\\/\\/login.netzooe.at\\/realms\\/ng\\/login-actions\\/authenticate?session_code=mocked"}};</script></html>'
)
MOCK_FOREIGN_LOGIN_PAGE: Final[str] = (
    '<html><script>const kcContext = {"url": {"loginAction": "https://other.invalid/target"}};</script></html>'
)
MOCK_TOKENS: Final[Mapping[str, str]] = {"access_token": MOCK_ACCESS}
MOCK_SESSION_URL: Final[str] = "https://eservice.netzooe.at/service/v1.0/session"
MOCK_LOGOUT_URL: Final[str] = "https://eservice.netzooe.at/service/logout"
MOCK_DASHBOARD_URL: Final[str] = "https://eservice.netzooe.at/service/v1.0/dashboard"
MOCK_PROFILE_URL: Final[str] = "https://eservice.netzooe.at/service/v1.0/consumptions/profile/active"
MOCK_API_URL: Final[str] = "https://eservice.netzooe.at/service/v1.0"
# Target of a mocked redirect on another host.
MOCK_OTHER_URL: Final[str] = "https://other.invalid/target"

MOCK_POD: Final[Pod] = Pod(
    contract_account_number="123",
    profile_type=ProfileType.ACTIVE_CURRENT,
    best_available_granularity=Granularity.QUARTER_OF_AN_HOUR,
    meter_point_administration_number="AT123",
    date_from="2026-01-01",
    date_to="2026-01-30",
)
