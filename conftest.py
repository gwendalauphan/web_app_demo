import pytest


@pytest.fixture(autouse=True)
def override_staticfiles_storage(settings):
    """
    Override static files storage for all tests to avoid requiring
    a pre-built staticfiles manifest (collectstatic) during test runs.
    """
    settings.STORAGES = {
        **settings.STORAGES,
        'staticfiles': {
            'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage',
        },
    }
