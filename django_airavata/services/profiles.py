"""User profiles in Airavata."""
from airavata.service.profile.user.cpi import UserProfileService
from airavata.service.profile.user.cpi.constants import USER_PROFILE_CPI_NAME
from django.conf import settings
from thrift_connector.connection_pool import ClientPool

from django_airavata.utils import (
    CustomThriftClient,
    MultiplexThriftClientMixin
)


class ProfilesConnection(MultiplexThriftClientMixin, CustomThriftClient):
    service_name = USER_PROFILE_CPI_NAME
    secure = settings.PROFILE_SERVICE_SECURE


class Profiles(ClientPool):

    def __init__(self):
        super().__init__(UserProfileService, settings.PROFILE_SERVICE_HOST, settings.PROFILE_SERVICE_PORT,
                         connection_class=ProfilesConnection, keepalive=settings.THRIFT_CLIENT_POOL_KEEPALIVE)
