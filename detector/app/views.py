from django.shortcuts import render
import json
import urllib.request
from urllib.parse import urlencode


# Create your views here.
def index(request):
    if request.method == 'POST':
        city = request.POST['city']
        query = urlencode({'q' : city , 'appid' : api_key})
        url = f'http://api.openweathermap.org/data/2.5/weather?{query}'
        res = urllib.request.urlopen(url).read()
        # res=  urllib.request.urlopen('http://api.openweathermap.org/data/2.5/weather?q='+city+'&appid=62ed01ff7b2677d46b4c4913ea042cec').read()
        json_data = json.loads(res)
        data =  {
            "country_code": str(json_data['sys']['country']),
            "coordinate": str(json_data['coord']['lon'])+ " "+ 
            str(json_data['coord']['lat']),
            "temp": str(json_data['main']['temp']) + 'k',
            "pressure": str(json_data['main']['pressure']),
            "humidity": str(json_data['main']['humidity']),
        }
    else:
        data = {}
    return render(request , 'index.html', {'data' : data, 'city': city})
