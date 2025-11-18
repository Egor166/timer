import tkinter.font
import time

window = tkinter.Tk()

window.geometry('550x450')

def get_date():
    cur_time = time.localtime()
    days = ['понедельник',
            'вторник',
            'среда',
            'четверг',
            'пятница',
            'суббота',
            'воскресенье'
            ]
    
    month = ['январь',
            'февраль',
            'март',
            'апрель',
            'май',
            'июнь',
            'июль',
            'август',
            'скнтябрь',
            'октябрь',
            'ноябрь',
            'декабрь',
            ]
    return f'{cur_time.tm_mday} {month[cur_time.tm_mon]}, {days[cur_time.tm_wday]}'

def get_time():
    cur_time = time.localtime()
    hour = cur_time.tm_hour if cur_time.tm_hour >= 10 else '0'+str(cur_time.tm_hour)
    min = cur_time.tm_min if cur_time.tm_min >= 10 else '0'+str(cur_time.tm_min)

    return f'{hour},{min}'

date = tkinter.Label(text=get_date(),font = 'helvetica 20 bold')
date.pack()

time = tkinter.Label(text=get_time(),font = 'helvetica 125')
time.pack()

window.mainloop()