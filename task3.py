# Date time module
import datetime as dt
from datetime import date
import calendar
from datetime import timedelta
now = dt.datetime.now()
print(now.strftime("%H-%M-%S"))
td_date = dt.date.today()
print(td_date.strftime("%d-%B-%Y"))

 # 20 days from today
 
cal_date = td_date + timedelta(days=20)
print(cal_date)

#Birthday weeday this year
month = 7
year = 2026
day = 14
this_year = dt.date(year, month , day)
print(this_year.strftime("%A"))

# Days remaining 

this_year = dt.date(2026, 12 , 31) - td_date
print(this_year)