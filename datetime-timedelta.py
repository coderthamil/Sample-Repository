from datetime import datetime,timedelta

now=datetime.now()
print(now)

future = now + timedelta(hours = 6.5)
print(future)

past=now  - timedelta(days =2)
print(past)

start = datetime(2025,10,27,10,0)
end = datetime(2025,10,27,7,00)
duration = end - start
print(start)
print(end)
print(duration)
