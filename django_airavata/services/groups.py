"""Groups of users in Airavata."""
from airavata.service.profile.groupmanager.cpi import GroupManagerService
from airavata.service.profile.groupmanager.cpi.constants import (
    GROUP_MANAGER_CPI_NAME
)
from django.conf import settings
from thrift_connector.connection_pool import ClientPool

from django_airavata.utils import (
    CustomThriftClient,
    MultiplexThriftClientMixin
)


class GroupsConnection(MultiplexThriftClientMixin, CustomThriftClient):
    service_name = GROUP_MANAGER_CPI_NAME
    secure = settings.PROFILE_SERVICE_SECURE


class Groups(ClientPool):

    def __init__(self):
        super().__init__(GroupManagerService, settings.PROFILE_SERVICE_HOST, settings.PROFILE_SERVICE_PORT,
                         connection_class=GroupsConnection, keepalive=settings.THRIFT_CLIENT_POOL_KEEPALIVE)
