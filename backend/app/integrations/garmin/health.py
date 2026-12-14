"""
Handles Garmin health/wellness endpoints
"""

class HealthAPI:

    def __init__(self, client):
        self.client = client

    # Heart rate
    def get_daily_heart_rate(self, calendar_date):
        """Return daily heart rate data for a calendar date."""
        return self.client.call(
            "/wellness-service/wellness/dailyHeartRate",
            query={"date": calendar_date},
        )

    def get_heart_rate_zones(self):
        """Return the current user's heart rate zones."""
        return self.client.call("/biometric-service/heartRateZones/v2")

    # HRV
    def get_daily_hrv(self, calendar_date):
        """Return HRV summary and readings for a calendar date."""
        return self.client.call(f"/hrv-service/hrv/{calendar_date}")

    def get_daily_hrv_summaries(self, start_date, end_date):
        """Return daily HRV summaries for an inclusive date range."""
        return self.client.call(
            f"/hrv-service/hrv/daily/{start_date}/{end_date}"
        )

    # Sleep 
    def get_daily_sleep(self, calendar_date):
        """Return daily sleep data for a calendar date."""
        return self.client.call(
            "/sleep-service/sleep/dailySleep",
            query={"date": calendar_date},
        )

    def get_daily_sleep_summaries(self, start_date, end_date):
        """Return daily sleep summaries for an inclusive date range."""
        return self.client.call(
            "/sleep-service/sleep/dailySleepSummariesByDate",
            query={"startDate": start_date, "endDate": end_date},
        )

    # Stress / Body Battery
    def get_daily_stress(self, start_date, end_date):
        """Return daily stress statistics for an inclusive date range."""
        return self.client.call(
            f"/usersummary-service/stats/stress/daily/{start_date}/{end_date}"
        )

    def get_daily_body_battery(self, start_date, end_date, chunks=None):
        """Return daily Body Battery data for an inclusive date range."""
        params = {"startDate": start_date, "endDate": end_date}
        if chunks is not None:
            params["chunks"] = chunks
        return self.client.call(
            "/wellness-service/wellness/bodyBattery/reports/daily",
            query=params,
        )

    # SpO2
    def get_daily_spo2(self, calendar_date):
        """Return daily SpO2 and acclimation data for a calendar date."""
        return self.client.call(
            f"/wellness-service/wellness/daily/spo2acclimation/{calendar_date}"
        )

    # VO2 Max / Fitness age
    def get_daily_vo2_max(self, start_date, end_date, sport=None):
        """Return daily VO2 Max data for an inclusive range, optionally by sport."""
        params = {"sport": sport} if sport else None
        return self.client.call(
            f"/metrics-service/metrics/maxmet/daily/{start_date}/{end_date}",
            query=params,
        )

    def get_fitness_age(self, calendar_date):
        """Return fitness age data for a calendar date."""
        return self.client.call(
            f"/fitnessage-service/fitnessage/v2/{calendar_date}"
        )

    # Daily summaries
    def get_daily_summaries(self, start_date, end_date):
        """Return user daily summaries for an inclusive date range."""
        return self.client.call(
            "/usersummary-service/v2/dailysummaries",
            query={"startDate": start_date, "endDate": end_date},
        )