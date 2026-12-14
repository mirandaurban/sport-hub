"""
Handles Garmin user profile, weight, hydration, nutrition, and steps endpoints
"""

class UserAPI:

    def __init__(self, client):
        self.client = client

    # Profile
    def get_user_profile_settings(self):
        """Return the current user's profile settings."""
        return self.client.call("/userprofile-service/userprofile/settings")

    # Steps
    def get_daily_steps(self, start_date, end_date):
        """Return daily step statistics for an inclusive date range."""
        return self.client.call(
            f"/usersummary-service/stats/steps/daily/{start_date}/{end_date}"
        )

    # Hydration
    def get_daily_hydration(self, start_date, end_date):
        """Return daily hydration statistics for an inclusive date range."""
        return self.client.call(
            f"/usersummary-service/stats/hydration/daily/{start_date}/{end_date}"
        )

    # Weight
    def get_effective_weight_goals(self, start_date, end_date):
        """Return effective weight goals for an inclusive date range."""
        return self.client.call(
            f"/goal-service/goal/user/effective/weightgoal/{start_date}/{end_date}"
        )

    def get_weight_measurements(self, start_date, end_date):
        """Return all weight data for an inclusive date range."""
        return self.client.call(
            f"/weight-service/weight/range/{start_date}/{end_date}",
            query={"includeAll": "true"},
        )

    # Nutrition
    def get_daily_food_logs(self, calendar_date):
        """Return nutrition food logs for a calendar date."""
        return self.client.call(
            f"/nutrition-service/food/logs/{calendar_date}"
        )

    # Daily user summary
    def get_user_daily_summary(self, calendar_date):
        """Return the full daily user summary for a calendar date."""
        return self.client.call(
            "/usersummary-service/usersummary/daily",
            query={"calendarDate": calendar_date},
        )
