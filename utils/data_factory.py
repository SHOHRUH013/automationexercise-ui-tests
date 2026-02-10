from dataclasses import dataclass
from datetime import datetime, UTC
import random
import string


def _rand(n=5):
    return "".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(n))


@dataclass
class UserData:
    name: str
    email: str
    password: str
    first_name: str
    last_name: str
    company: str
    address1: str
    address2: str
    country: str
    state: str
    city: str
    zipcode: str
    mobile: str


def generate_user() -> UserData:
    stamp = datetime.now(UTC).strftime("%Y%m%d%H%M%S")
    return UserData(
        name=f"TestUser{stamp}",
        email=f"test_{stamp}_{_rand()}@example.com",
        password="StrongPass123!",
        first_name="Test",
        last_name="User",
        company="Bright Technology",
        address1="1 Smart Street",
        address2="Apt 10",
        country="India",
        state="Tashkent",
        city="Tashkent",
        zipcode="100000",
        mobile="998901234567",
    )
