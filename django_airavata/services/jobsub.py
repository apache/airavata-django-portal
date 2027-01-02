"""Launches and cancels runs through Airavata, which submits the jobs."""
from airavata_django_portal_sdk import services


class Jobsub(services.Jobsub):

    def launch(self, authzToken, airavataExperimentId, gatewayId):
        services.get('records').launchExperiment(authzToken, airavataExperimentId, gatewayId)

    def cancel(self, authzToken, airavataExperimentId, gatewayId):
        services.get('records').terminateExperiment(authzToken, airavataExperimentId, gatewayId)
