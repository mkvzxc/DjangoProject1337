from django.shortcuts import render
from datetime import datetime


def index(request):
    users = [
        {'login': 'ivan_petrov', 'email': 'ivan@example.com', 'reg_time': '2024-01-15 10:30:00'},
        {'login': 'maria_sidorova', 'email': 'maria@example.com', 'reg_time': '2024-02-20 14:15:00'},
        {'login': 'alex_smirnov', 'email': 'alex@example.com', 'reg_time': '2024-03-10 09:45:00'},
        {'login': 'elena_kuznetsova', 'email': 'elena@example.com', 'reg_time': '2024-04-05 16:20:00'},
        {'login': 'dmitry_vasiliev', 'email': 'dmitry@example.com', 'reg_time': '2024-05-12 11:00:00'},
    ]

    context = {
        'users': users
    }

    return render(request, 'index.html', context)