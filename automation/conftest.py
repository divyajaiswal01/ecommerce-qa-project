import pytest

@pytest.fixture(scope="session")
def base_url():
    return "https://demowebshop.tricentis.com"
