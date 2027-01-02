"""Accounts in Keycloak, managed through Airavata."""
from airavata.service.profile.iam.admin.services.cpi import IamAdminServices
from airavata.service.profile.iam.admin.services.cpi.constants import (
    IAM_ADMIN_SERVICES_CPI_NAME
)
from django.conf import settings
from thrift_connector.connection_pool import ClientPool

from django_airavata.utils import (
    CustomThriftClient,
    MultiplexThriftClientMixin
)


class AccountsConnection(MultiplexThriftClientMixin, CustomThriftClient):
    service_name = IAM_ADMIN_SERVICES_CPI_NAME
    secure = settings.PROFILE_SERVICE_SECURE


class Accounts(ClientPool):

    def __init__(self):
        super().__init__(IamAdminServices, settings.PROFILE_SERVICE_HOST, settings.PROFILE_SERVICE_PORT,
                         connection_class=AccountsConnection, keepalive=settings.THRIFT_CLIENT_POOL_KEEPALIVE)
