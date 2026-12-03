---
sidebar_position: 5
---

# Usage

## Read data

```python
import asyncio
from typing import Any

from netzooe_eservice_api import NetzOOEeServiceAPI

from aiohttp import ClientSession


async def main():
    async with ClientSession() as session:
        client: NetzOOEeServiceAPI = NetzOOEeServiceAPI(
            username="test",
            password="test",
            session=session,
        )

        # Get dashboard data, e.g. the points of delivery
        dashboard: dict[str, Any] = await client.dashboard()

        for pod in dashboard["podList"]:
            # Get the details of a point of delivery, e.g. contracts, readings, trends and energy communities
            detail: dict[str, Any] = await client.dashboard_pod_detail(pod["pod"])
            print(detail["meterPointAdministrationNumber"], detail["energyCommunityData"]["timeslices"])


asyncio.run(main())
```

## Session

All methods of `NetzOOEeServiceAPI` are asynchronous. The client logs in automatically on the first request and
logs in again once if the session has expired. The data methods return the raw JSON response of the portal.

The client logs in with the login form of the portal (Keycloak at `login.netzooe.at`), like a browser. Only the login
with username and password is supported, not the login with Google, Facebook, Apple or ID Austria.

A passed `aiohttp` `ClientSession` is never closed by the client. Without a passed session, the client creates its
own and closes it on `logout()` and if a login fails. Every request times out after 30 seconds (`API_DEFAULT_TIMEOUT`),
also with a passed session.

The cookies of the portal are removed from a passed session on `logout()` and if a login fails, the cookies of the
login server after each login, so the login does not stay in a session that is shared with other code. Redirects are
never followed, a redirect of the portal raises an `APIError` with its HTTP status.

| Method     | Portal endpoint                                                          | Description                                                                                                                                                             |
|------------|--------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `login()`  | Keycloak login form and token endpoint, then `GET /service/v1.0/session` | Logs in and gets a new XSRF token. Optional, the client logs in automatically.                                                                                          |
| `logout()` | `GET /service/logout`                                                    | Logs out and resets the XSRF token. A running login is cancelled and raises an `APIError`. A session created by the client is closed, a passed session is never closed. |

## Endpoints

See the [API client](/api) for all parameters and return values.

| Method                                                             | Portal endpoint                                  | Returns                                                                                 |
|--------------------------------------------------------------------|--------------------------------------------------|-----------------------------------------------------------------------------------------|
| `dashboard()`                                                      | `GET /service/v1.0/dashboard`                    | Dashboard data, e.g. business partners and points of delivery (`podList`)               |
| `dashboard_pod_detail(meter_point_administration_number)`          | `GET /service/v1.0/dashboard/podDetail/{pod}`    | Details of a point of delivery, e.g. contracts, readings, trends and energy communities |
| `consents(*, status=None)`                                         | `GET /service/v1.0/consents`                     | Data sharing consents                                                                   |
| `consent_requests()`                                               | `GET /service/v1.0/consent-requests`             | Data sharing consent requests, e.g. of energy communities                               |
| `consumptions_profiles(*, branch=None, active_only=None)`          | `GET /service/v1.0/consumptions/profiles`        | Consumption profiles of all points of delivery                                          |
| `consumptions_profile_active(pods, *, dimension=Dimension.ENERGY)` | `POST /service/v1.0/consumptions/profile/active` | Measured values of one or more points of delivery in a time range                       |

### Parameters

| Parameter                           | Type                                                                     | Description                                                                                                                           |
|-------------------------------------|--------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| `branch`                            | A `Branch` member, an iterable of members (e.g. a list) or `None`        | Only returns entries of these branches (`ELECTRICITY`, `GAS`). `None`, an empty list or both branches return all.                     |
| `active_only`                       | `bool` or `None`                                                         | `True` only returns active points of delivery. `None` returns all.                                                                    |
| `status`                            | A `ConsentStatus` member, an iterable of members (e.g. a list) or `None` | `REQUESTED`, `QR_CODE_SENT`, `ACTIVE`, `ACTIVE_UNCHANGEABLE`, `TIMEOUT`, `REVOKED`, `CONCLUDED`. `None` or an empty list returns all. |
| `meter_point_administration_number` | `str`                                                                    | Meter point administration number (Zählpunktnummer), e.g. `pod` of `dashboard()["podList"]`.                                          |
| `pods`                              | `list[ConsumptionsProfilePod]`                                           | Points of delivery and the time range to request, see [Consumption profile](#consumption-profile).                                    |
| `dimension`                         | `Dimension`                                                              | `ENERGY` (default), `POWER` or `VOLUME`.                                                                                              |

All enums and their values are listed under [Constants](/constants).

## Consumption profile

`consumptions_profile_active()` takes a list of [`ConsumptionsProfilePod`](/types#consumptionsprofilepod)
dictionaries. The values for `profile_type` and `best_available_granularity` can be taken from `profileType` and
`granularity` of the profiles in `consumptions_profiles()` or `dashboard_pod_detail()`.

```python
from netzooe_eservice_api import ConsumptionsProfilePod
from netzooe_eservice_api import Dimension
from netzooe_eservice_api import Granularity
from netzooe_eservice_api import ProfileType

profile: list[dict[str, Any]] = await client.consumptions_profile_active(
    pods=[
        ConsumptionsProfilePod(
            contract_account_number="123456789012",
            profile_type=ProfileType.ACTIVE_CURRENT,
            best_available_granularity=Granularity.QUARTER_OF_AN_HOUR,
            meter_point_administration_number="AT0031000000000000000000000000000",
            date_from="2026-01-01",
            date_to="2026-01-31",
        ),
    ],
    dimension=Dimension.ENERGY,
)
```

## Migration from 1.x

Since the migration of the portal in December 2026, its data is organized by point of delivery. The removed
endpoints answer with 404, so version 2.0 removed their methods. The names follow the portal endpoints and fields:

| 1.x                                                                   | 2.0                                                                                            |
|-----------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| `dashboard()["contractAccounts"]`                                     | `dashboard()["podList"]`                                                                       |
| `contract_accounts(business_partner_number, contract_account_number)` | `dashboard_pod_detail(meter_point_administration_number)`, the contracts are under `contracts` |
| `contract_accounts(...)["contracts"][...]["energyCommunityData"]`     | `dashboard_pod_detail(...)["energyCommunityData"]`                                             |
| `dashboard_headers(branch, active_only=...)`                          | `dashboard()["podList"]`, each entry has `branch` and `podActive`                              |
| `consent_requests(status)`, `ConsentRequestsStatus`                   | `consent_requests()`, the portal has no status filter anymore                                  |
| `consumptions_profile(pods, dimension)`                               | `consumptions_profile_active(pods, dimension=...)`                                             |
| `consents(status)`, `consumptions_profiles(branch)`                   | `consents(status=...)`, `consumptions_profiles(branch=...)`                                    |
| `Pod`                                                                 | `ConsumptionsProfilePod`                                                                       |
| `ConsentsStatus`                                                      | `ConsentStatus`                                                                                |
| `ConsumptionsProfilesBranch`                                          | `Branch`                                                                                       |
| `ConsumptionsDimension`                                               | `Dimension`                                                                                    |
| `xsrf_token`, `headers`                                               | Removed, the client handles the login itself                                                   |

## Errors

All errors are subclasses of `APIError`, see [Errors](/errors):

| Exception             | Raised when                                                                                                                                                                                                      |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `AuthenticationError` | The credentials were rejected (HTTP 401), also after a new login                                                                                                                                                 |
| `InvalidJsonError`    | The response is not valid JSON, e.g. the maintenance page ("Wartungsseite")                                                                                                                                      |
| `APIError`            | Any other HTTP or connection error, a `logout()` during the login, or a filter or `dimension` that is no member of its enum (e.g. a plain string). `status` holds the HTTP status, `detail` the original message |

The message of an error (`str(error)`) contains no credentials or tokens. `detail` holds the raw response body of
the portal, which may contain customer data, do not log it.
