"""
Handles Garmin women's health endpoints (menstrual cycle)
"""

class WomensHealthAPI:

    def __init__(self, client):
        self.client = client

    def get_menstrual_cycle_summary(self, calendar_date):
        """Return menstrual-cycle summary data for a calendar date."""
        return self.client.call(
            f"/periodichealth-service/menstrualcycle/summary/{calendar_date}"
        )

    def get_menstrual_cycle_day_view(self, calendar_date, today_date):
        """Return the menstrual-cycle day view for a calendar date."""
        return self.client.call(
            f"/periodichealth-service/menstrualcycle/dayview/{calendar_date}",
            query={"todayDate": today_date},
        )