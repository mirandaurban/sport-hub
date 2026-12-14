import pytest
from app.integrations.garmin.client import GarminClient
from app.integrations.garmin.activities import ActivitiesAPI
from app.integrations.garmin.health import HealthAPI
from app.integrations.garmin.womens_health import WomensHealthAPI
from app.integrations.garmin.user import UserAPI


@pytest.fixture(scope="session")
def client():
    c = GarminClient()
    c.connect()
    yield c
    c.close()


@pytest.fixture(scope="session")
def activities(client):
    return ActivitiesAPI(client)


@pytest.fixture(scope="session")
def health(client):
    return HealthAPI(client)


@pytest.fixture(scope="session")
def womens_health(client):
    return WomensHealthAPI(client)


@pytest.fixture(scope="session")
def user(client):
    return UserAPI(client)


@pytest.fixture(scope="module")
def vcr_config():
    return {
        "filter_headers": [
            "authorization",
            "cookie",
            "set-cookie",
            "x-api-key",
        ],
        "filter_query_parameters": ["access_token", "refresh_token"],
    }