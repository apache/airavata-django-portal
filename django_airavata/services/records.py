"""Projects, runs, applications and files: the Airavata API."""
from airavata.api import Airavata
from airavata_django_portal_sdk.services import NotSupported
from django.conf import settings
from thrift_connector.connection_pool import ClientPool

from django_airavata.utils import CustomThriftClient


class RecordsConnection(CustomThriftClient):
    secure = settings.AIRAVATA_API_SECURE


class Records(ClientPool):

    def __init__(self):
        super().__init__(Airavata, settings.AIRAVATA_API_HOST, settings.AIRAVATA_API_PORT,
                         connection_class=RecordsConnection, keepalive=settings.THRIFT_CLIENT_POOL_KEEPALIVE)

    def recordJob(self, experimentId, state, jobId=None, error='', outputs=None):
        raise NotSupported('Airavata follows only the jobs that it submits itself')
