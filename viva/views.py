from django.shortcuts import render

def index(request):
    context = {
               'name':'umar',
               'profession':'developer',
               'age': 30,
               'state': 'kano',
               'id': 1,
               'level': '400'
    }
    return render(request, 'viva/index.html', context)
 