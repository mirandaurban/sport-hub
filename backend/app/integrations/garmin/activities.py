
"""
Handles Garmin activity endpoints
"""

class ActivitiesAPI:

    def __init__(self, client):
        self.client = client

    def get_activity_types(self):
        """Retrieve a list of all activities types."""
        return self.client.call(
            "/activity-service/activity/activityTypes/simple"
        )

    def get_activity(self, activity_id):
        """Retrieve details for a specific activity."""
        activity_id = str(activity_id) 
        return self.client.call(
            f"/activity-service/activity/{activity_id}"
        )

    def get_activity_workouts(self, activity_id):
        """Retrieve workouts performed during a specific activity."""
        activity_id = str(activity_id) 
        return self.client.call(
            f"/activity-service/activity/{activity_id}/workouts"
        )

    def get_activities(
        self,
        start=0,
        limit=20,
        start_date=None,
        end_date=None,
        activity_type=None,
        activity_sub_type=None,
    ):
        """Retrieve a list of activities according to the filters given."""
        params = {"start": start, "limit": limit}
        if start_date is not None:
            params["startDate"] = start_date
        if end_date is not None:
            params["endDate"] = end_date
        if activity_type is not None:
            params["activityType"] = activity_type
        if activity_sub_type is not None:
            params["activitySubType"] = activity_sub_type
        return self.client.call(
            "/activitylist-service/activities/search/activities",
            query=params,
        )

    def download_activity(self, activity_id):
        activity_id = str(activity_id)
        return self.client.call(
            f"/download-service/files/activity/{activity_id}",
            headers={
                "Accept": "application/zip, application/x-zip-compressed, application/octet-stream"
            },
        )

    def get_wellness_activities(self, from_date, until_date):
        """Retrieve wellness activity summaries for an inclusive date range."""
        return self.client.call(
            f"/wellnessactivity-service/activity/summary/range/{from_date}/{until_date}"
        )
