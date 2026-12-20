from datetime import datetime

datetime_str = '0:0:9'

datetime_object = datetime.strptime(datetime_str,'%H:%M:%S')

print(type(datetime_object))
print(datetime_object)