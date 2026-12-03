# Copyright 2026 Michael Hacker
# SPDX-License-Identifier: Apache-2.0
"""Shared pytest fixtures."""

import secrets

import pytest

from tests.test_api_data import MOCK_RANDOM


@pytest.fixture(autouse=True)
def fixed_random_values(monkeypatch: pytest.MonkeyPatch) -> None:
    """Make the random code verifier of the login predictable, so the recorded requests stay the same.

    Parameters
    ----------
    monkeypatch
        Fixture to patch `secrets.token_urlsafe()`.

    """

    def token_urlsafe(_nbytes: int | None = None) -> str:
        """Return the mocked random value.

        Parameters
        ----------
        _nbytes
            Ignored number of random bytes.

        Returns
        -------
        str
            The mocked random value.

        """
        return MOCK_RANDOM

    monkeypatch.setattr(secrets, "token_urlsafe", token_urlsafe)
