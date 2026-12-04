from datetime import datetime, timezone, timedelta
#from timezone import TimeZone
"""x = datetime.now()
timezone = x.astimezone()

print(x)
print(x.year)
print(x.month)
print(x.day)

print(x.strftime("%A"))
print(x.strftime("%a"))
print(x.strftime("%w"))
print(x.strftime("%p"))
#print(x.strftime("%Z"))
print(timezone.tzinfo)"""
wat = timezone(timedelta(hours = 1), "WAT")
local = datetime.now(wat)
print(wat)
print(local.astimezone(timezone.utc))

#pycharm https://www.jetbrains.com/pycharm/download/?section=windows


