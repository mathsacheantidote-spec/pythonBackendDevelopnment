from django.shortcuts import render
from django.http import HttpResponse
from .models import Feature

# Create your views heres.
def index(request):
    # context = {
    #     'name' : 'Paxil',
    #     'age' : 90,
    #     'nationality' : 'indian',
    # }
    feature1 = Feature()
    feature1.id =0 
    feature1.name = 'Wedding Website Making @NIET.'
    feature1.details = 'We have wide range of wedding websites for all the couples of the college.'
    return render(request ,'index.html' ,{'feature' : feature1} )

def counter(request):
    text = request.POST['text']
    amount_of_words = len(text.split())
    return render(request, 'counter.html', {'amount': amount_of_words})