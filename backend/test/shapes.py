"""
Get shapes from the API's responses
"""
import json
import zipfile
import io
from datetime import date
from pathlib import Path

from app.integrations.garmin.client import GarminClient
from app.integrations.garmin.activities import ActivitiesAPI
from app.integrations.garmin.health import HealthAPI
from app.integrations.garmin.womens_health import WomensHealthAPI
from app.integrations.garmin.user import UserAPI

DATE = "2026-11-10"
START_DATE = "2026-11-01"
END_DATE = "2026-11-10"
EXAMPLE_ACTIVITY = "25043824747"
OUT = Path(__file__).parent / "out" / "shapes.json"


def shape(value, max_items=2, depth=0, max_depth=4):
    """Get the structure of the responses."""
    if depth > max_depth:
        return {"type": type(value).__name__, "truncated": True}

    if value is None:
        return {"type": "null"}

    if isinstance(value, (bytes, bytearray)):
        info = {"type": "bytes", "length": len(value)}
        if value[:2] == b"PK":
            try:
                with zipfile.ZipFile(io.BytesIO(value)) as z:
                    info["zip_files"] = z.namelist()
            except zipfile.BadZipFile:
                info["zip_files"] = "invalid zip"
        return info

    if isinstance(value, list):
        return {
            "type": "list",
            "length": len(value),
            "items": [shape(v, max_items, depth + 1, max_depth) for v in value[:max_items]],
        }

    if isinstance(value, dict):
        return {
            "type": "dict",
            "keys": sorted(value.keys()),
            "values": {
                k: shape(v, max_items, depth + 1, max_depth)
                for k, v in value.items()
            },
        }

    return {"type": type(value).__name__, "value": value}


def run(label, fn, *args, **kwargs):
    print(f"→ {label}")
    try:
        result = fn(*args, **kwargs)
        return {"ok": True, "shape": shape(result)}
    except Exception as e:
        print(f"  ✗ {type(e).__name__}: {e}")
        return {"ok": False, "error": f"{type(e).__name__}: {e}"}


def main():
    client = GarminClient()
    try:
        client.connect()
        activities = ActivitiesAPI(client)
        health = HealthAPI(client)
        womens = WomensHealthAPI(client)
        user = UserAPI(client)

        shapes = {
            "activities": {
                "get_activity_types": run("activities.get_activity_types",
                                          activities.get_activity_types),
                "get_activities": run("activities.get_activities",
                                      activities.get_activities, limit=5),
                "get_activities_with_filters": run(
                    "activities.get_activities (filters)",
                    activities.get_activities,
                    start=0, limit=5,
                    start_date=START_DATE, end_date=END_DATE,
                ),
                "get_activity": run("activities.get_activity",
                                    activities.get_activity, EXAMPLE_ACTIVITY),
                "get_activity_workouts": run("activities.get_activity_workouts",
                                             activities.get_activity_workouts,
                                             EXAMPLE_ACTIVITY),
                "download_activity": run("activities.download_activity",
                                         activities.download_activity,
                                         EXAMPLE_ACTIVITY),
                "get_wellness_activities": run("activities.get_wellness_activities",
                                               activities.get_wellness_activities,
                                               START_DATE, END_DATE),
            },
            "health": {
                "get_daily_heart_rate": run("health.get_daily_heart_rate",
                                            health.get_daily_heart_rate, DATE),
                "get_heart_rate_zones": run("health.get_heart_rate_zones",
                                            health.get_heart_rate_zones),
                "get_daily_hrv": run("health.get_daily_hrv",
                                     health.get_daily_hrv, DATE),
                "get_daily_hrv_summaries": run("health.get_daily_hrv_summaries",
                                               health.get_daily_hrv_summaries,
                                               START_DATE, END_DATE),
                "get_daily_sleep": run("health.get_daily_sleep",
                                       health.get_daily_sleep, DATE),
                "get_daily_sleep_summaries": run("health.get_daily_sleep_summaries",
                                                 health.get_daily_sleep_summaries,
                                                 START_DATE, END_DATE),
                "get_daily_stress": run("health.get_daily_stress",
                                        health.get_daily_stress,
                                        START_DATE, END_DATE),
                "get_daily_body_battery": run("health.get_daily_body_battery",
                                              health.get_daily_body_battery,
                                              START_DATE, END_DATE),
                "get_daily_body_battery_with_chunks": run(
                    "health.get_daily_body_battery (chunks=1)",
                    health.get_daily_body_battery,
                    START_DATE, END_DATE, chunks=1,
                ),
                "get_daily_spo2": run("health.get_daily_spo2",
                                      health.get_daily_spo2, DATE),
                "get_daily_vo2_max": run("health.get_daily_vo2_max",
                                         health.get_daily_vo2_max,
                                         START_DATE, END_DATE),
                "get_fitness_age": run("health.get_fitness_age",
                                       health.get_fitness_age, DATE),
                "get_daily_summaries": run("health.get_daily_summaries",
                                           health.get_daily_summaries,
                                           START_DATE, END_DATE),
            },
            "womens_health": {
                "get_menstrual_cycle_summary": run(
                    "womens.get_menstrual_cycle_summary",
                    womens.get_menstrual_cycle_summary, DATE,
                ),
                "get_menstrual_cycle_day_view": run(
                    "womens.get_menstrual_cycle_day_view",
                    womens.get_menstrual_cycle_day_view, DATE, DATE,
                ),
            },
            "user": {
                "get_user_profile_settings": run("user.get_user_profile_settings",
                                                 user.get_user_profile_settings),
                "get_daily_steps": run("user.get_daily_steps",
                                       user.get_daily_steps, START_DATE, END_DATE),
                "get_daily_hydration": run("user.get_daily_hydration",
                                           user.get_daily_hydration,
                                           START_DATE, END_DATE),
                "get_effective_weight_goals": run("user.get_effective_weight_goals",
                                                  user.get_effective_weight_goals,
                                                  START_DATE, END_DATE),
                "get_weight_measurements": run("user.get_weight_measurements",
                                               user.get_weight_measurements,
                                               START_DATE, END_DATE),
                "get_daily_food_logs": run("user.get_daily_food_logs",
                                           user.get_daily_food_logs, DATE),
            },
        }

        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(shapes, indent=2, ensure_ascii=False, default=str))
        print(f"\n✔ Escrito {OUT}")
    finally:
        client.close()


if __name__ == "__main__":
    main()