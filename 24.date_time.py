import datetime

#we can assign to the date to the variable like this
b_date = datetime.date(2003,6,29)
print(b_date)

#we can get today date using datetime module like this
today = datetime.date.today()
print(today)

#we can print the representation of days like this
print(b_date.strftime('%A, %B %d, %Y'))

#we can calculate age 
age = today - b_date
print(age)


t = datetime.time(9, 30,45,10000)
print(t)

print(t.hour)
print(t.minute)
print(t.second)

#we can get today date and time using datetime module like this
td = datetime.datetime.today()
print(td) #print the today date and real time
print(td.hour) #print only hours
print(td.minute) #print only minutes
print(td.second) #print only second

#we can calculate date or time(add or sub date or time) using timedelta
t_delta = datetime.timedelta(hours=20)
print(td + t_delta)