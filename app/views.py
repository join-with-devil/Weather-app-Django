from django.shortcuts import render
import requests
from django.conf import settings
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url='login')
def index(request):
    icon_new={
        "01d":'sun',
        "01n":'sun',
        "02d":'cloud',
        "02n":'cloud',
        "03d":'cloud',
        "03n":'cloud',
        "04d":'drizzle',
        "04n":'drizzle',
        "09d":'rain',
        "09n":'rain',
        "10d":'rain',
        "10n":'rain',
        "13d":'snow',
        '13n':'snow',
    }
    data='data'
    place='Nandyal'
    temp='36'
    wind='3.14'
    humidity='46'
    icon_new='04d'
    weather=''

    if request.method=="POST":
        city=request.POST.get('city')

        data=requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={settings.API_KEY}').json()
        # print(data)
        icon_new=data['weather'][0]['icon']
        print(icon_new)
        weather=data['weather'][0]['description']
        place=data['name']
        temp=data['main']['temp']
        wind=data['wind']['speed']
        humidity=data['main']['humidity']
    

    context={
        'data':data,
        'place':place,
        'temp':temp,
        'wind':wind,
        # 'temp':round(temp-273.15),
        # 'wind':round(wind*3.6,2),
        'humidity':humidity,
        'icon_new':icon_new,
        'weather':weather
    }    
    return render(request,'main.html',context)