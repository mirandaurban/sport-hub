"""
Testing Garmin endpoints.
"""
import pytest
import io, zipfile

DATE = "2026-11-10"
START_DATE = "2026-11-01"
END_DATE = "2026-11-10"
EXAMPLE_ACTIVITY = "25043824747"


# ---------------------------------------------------------------------------
# Activities
# ---------------------------------------------------------------------------

@pytest.mark.vcr
def test_get_activity_types(activities):
    data = activities.get_activity_types()
    assert data is not None
    print(f"\nActivity types: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_activities(activities):
    data = activities.get_activities(limit=5)
    assert isinstance(data, list)
    assert len(data) > 0
    print(f"\nActivities (first 5): {str(data)[:200]}")


@pytest.mark.vcr
def test_get_activities_with_filters(activities):
    data = activities.get_activities(
        start=0,
        limit=5,
        start_date=START_DATE,
        end_date=END_DATE,
    )
    assert isinstance(data, list)
    print(f"\nFiltered activities: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_activity(activities):
    data = activities.get_activity(EXAMPLE_ACTIVITY)
    assert data is not None
    print(f"\nSpecific activity: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_activity_workouts(activities):
    data = activities.get_activity_workouts(EXAMPLE_ACTIVITY)
    assert data is not None
    print(f"\nActivity workouts: {str(data)[:200]}")


@pytest.mark.vcr
def test_download_activity(activities):
    data = activities.download_activity(EXAMPLE_ACTIVITY)
    assert isinstance(data, (bytes, bytearray))
    assert len(data) > 0
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        assert len(z.namelist()) > 0
    print(f"\nActivity ZIP size: {len(data)} bytes, files={z.namelist()}")


@pytest.mark.vcr
def test_get_wellness_activities(activities):
    data = activities.get_wellness_activities(START_DATE, END_DATE)
    assert data is not None
    print(f"\nWellness activities: {str(data)[:200]}")


# ---------------------------------------------------------------------------
# Health
# ---------------------------------------------------------------------------

@pytest.mark.vcr
def test_get_daily_heart_rate(health):
    data = health.get_daily_heart_rate(DATE)
    assert data is not None
    print(f"\nHeart rate: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_heart_rate_zones(health):
    data = health.get_heart_rate_zones()
    assert data is not None
    print(f"\nHeart rate zones: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_hrv(health):
    data = health.get_daily_hrv(DATE)
    assert data is not None
    print(f"\nHRV: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_hrv_summaries(health):
    data = health.get_daily_hrv_summaries(START_DATE, END_DATE)
    assert data is not None
    print(f"\nHRV summaries: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_sleep(health):
    data = health.get_daily_sleep(DATE)
    assert data is not None
    print(f"\nSleep: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_sleep_summaries(health):
    data = health.get_daily_sleep_summaries(START_DATE, END_DATE)
    assert data is not None
    print(f"\nSleep summaries: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_stress(health):
    data = health.get_daily_stress(START_DATE, END_DATE)
    assert data is not None
    print(f"\nStress: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_body_battery(health):
    data = health.get_daily_body_battery(START_DATE, END_DATE)
    assert data is not None
    print(f"\nBody battery: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_body_battery_with_chunks(health):
    data = health.get_daily_body_battery(START_DATE, END_DATE, chunks=1)
    assert data is not None
    print(f"\nBody battery (chunks=1): {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_spo2(health):
    data = health.get_daily_spo2(DATE)
    assert data is not None
    print(f"\nSpO2: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_vo2_max(health):
    data = health.get_daily_vo2_max(START_DATE, END_DATE)
    assert data is not None
    print(f"\nVO2 max: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_fitness_age(health):
    data = health.get_fitness_age(DATE)
    assert data is not None
    print(f"\nFitness age: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_summaries(health):
    data = health.get_daily_summaries(START_DATE, END_DATE)
    assert data is not None
    print(f"\nDaily summaries: {str(data)[:200]}")


# ---------------------------------------------------------------------------
# Women's health
# ---------------------------------------------------------------------------

@pytest.mark.vcr
def test_get_menstrual_cycle_summary(womens_health):
    data = womens_health.get_menstrual_cycle_summary(DATE)
    assert data is not None
    print(f"\nMenstrual cycle summary: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_menstrual_cycle_day_view(womens_health):
    data = womens_health.get_menstrual_cycle_day_view(DATE, DATE)
    assert data is not None
    print(f"\nMenstrual cycle day view: {str(data)[:200]}")


# ---------------------------------------------------------------------------
# User
# ---------------------------------------------------------------------------

@pytest.mark.vcr
def test_get_user_profile_settings(user):
    data = user.get_user_profile_settings()
    assert data is not None
    print(f"\nUser profile settings: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_steps(user):
    data = user.get_daily_steps(START_DATE, END_DATE)
    assert data is not None
    print(f"\nDaily steps: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_hydration(user):
    data = user.get_daily_hydration(START_DATE, END_DATE)
    assert data is not None
    print(f"\nDaily hydration: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_effective_weight_goals(user):
    data = user.get_effective_weight_goals(START_DATE, END_DATE)
    assert data is not None
    print(f"\nEffective weight goals: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_weight_measurements(user):
    data = user.get_weight_measurements(START_DATE, END_DATE)
    assert data is not None
    print(f"\nWeight measurements: {str(data)[:200]}")


@pytest.mark.vcr
def test_get_daily_food_logs(user):
    data = user.get_daily_food_logs(DATE)
    assert data is not None
    print(f"\nDaily food logs: {str(data)[:200]}")