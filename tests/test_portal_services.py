from unittest import mock

from airavata.api import Airavata
from airavata_django_portal_sdk import services
from django.test import SimpleTestCase

from django_airavata import utils
from django_airavata.services.jobsub import Jobsub


class PortalServicesTests(SimpleTestCase):

    def test_airavata_by_default(self):
        for pool, service in ((utils.airavata_api_client_pool, Airavata),
                              (utils.group_manager_client_pool, utils.GroupManagerService),
                              (utils.iamadmin_client_pool, utils.IamAdminServices),
                              (utils.user_profile_client_pool, utils.UserProfileService)):
            self.assertIs(pool.service, service)

    def test_airavata_launches_and_cancels(self):
        with mock.patch.object(services, 'get') as get:
            Jobsub().launch('token', 'run', 'gateway')
            Jobsub().cancel('token', 'run', 'gateway')
        get.return_value.launchExperiment.assert_called_once_with('token', 'run', 'gateway')
        get.return_value.terminateExperiment.assert_called_once_with('token', 'run', 'gateway')
