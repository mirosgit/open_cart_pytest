from __future__ import annotations

import random
from typing import Optional

from faker import Faker

from opencart.data.models import UserData


class UserFactory:

    _faker = Faker()

    @classmethod
    def build(
        cls,
        *,
        email: Optional[str] = None,
        subscribe_newsletter: Optional[bool] = None,
    ) -> UserData:
        password = cls._faker.password(length=10, special_chars=False)
        return UserData(
            first_name=cls._faker.first_name(),
            last_name=cls._faker.last_name(),
            email=email or cls._faker.unique.email(domain="example.com"),
            telephone=cls._faker.msisdn()[:11],
            password=password,
            subscribe_newsletter=(
                subscribe_newsletter
                if subscribe_newsletter is not None
                else bool(random.getrandbits(1))
            ),
        )
