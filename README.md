# Netz OÖ eService API

<!--start-home-->
A Python library for the API of the Netz Oberösterreich eService portal.

> **Note:** This is an unofficial library. It is not affiliated with or supported by Netz Oberösterreich GmbH. For
> support, open an [issue](https://github.com/superbox-dev/netzooe_eservice_api/issues/new/choose).

![coverage-badge](https://raw.githubusercontent.com/superbox-dev/netzooe_eservice_api/main/coverage-badge.svg)

[![CI](https://github.com/superbox-dev/netzooe_eservice_api/actions/workflows/ci.yml/badge.svg?branch=main)][workflow-ci]
![Typing: strict][typing-strict]
![Code style: Ruff][code-ruff]

[workflow-ci]: https://github.com/superbox-dev/netzooe_eservice_api/actions/workflows/ci.yml
[typing-strict]: https://img.shields.io/badge/typing-strict-green.svg
[code-ruff]: https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v1.json

## Getting started

```bash
pip install netzooe_eservice_api
```

```python
import asyncio

from netzooe_eservice_api import NetzOOEeServiceAPI

from aiohttp import ClientSession


async def main():
    async with ClientSession() as session:
        client = NetzOOEeServiceAPI(username="test", password="test", session=session)
        print(await client.dashboard())


asyncio.run(main())
```

See [Usage](https://superbox-dev.github.io/netzooe_eservice_api/usage) for all endpoints, consumption profiles and
errors.

<!--end-home-->

## Documentation

**[Read the documentation](https://superbox-dev.github.io/netzooe_eservice_api/)** for usage, the API reference and
errors.

## Changelog

The [changelog](https://superbox-dev.github.io/netzooe_eservice_api/changelog) lists the new features, changes and fixes
of every release. Check it before you update.

<!--start-contributing-->

## Get involved

Found a bug or have an idea? [Open an issue](https://github.com/superbox-dev/netzooe_eservice_api/issues/new/choose).
Code is welcome too, the [contribution guide](https://superbox-dev.github.io/netzooe_eservice_api/contributing) shows
how to start.

<!--end-contributing-->

## Donation

<!--start-donation-->

I put a lot of time into this project. If you like it, you can support me with a donation.

[![GitHub Sponsors](https://img.shields.io/badge/GitHub-Sponsor-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white)][sponsors]
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Support-FF5E5B?style=for-the-badge&logo=kofi&logoColor=white)][kofi]
[![PayPal](https://img.shields.io/badge/PayPal-Donate-003087?style=for-the-badge&logo=paypal&logoColor=white)][paypal]

[sponsors]: https://github.com/sponsors/superbox-dev
[kofi]: https://ko-fi.com/superbox
[paypal]: https://www.paypal.biz/superboxdev

<!--end-donation-->
