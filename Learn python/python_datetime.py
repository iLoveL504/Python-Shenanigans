from datetime import date, datetime
from zoneinfo import ZoneInfo


dt_utc = datetime.now(ZoneInfo("UTC"))
now = datetime.now()

today = date.today()
new_year = date(year = 2027, month = 1, day = 1)
time_for_new_year = new_year - today


print(type(time_for_new_year))
