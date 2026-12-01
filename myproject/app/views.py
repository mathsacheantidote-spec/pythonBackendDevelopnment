from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User, auth
from django.contrib import messages
from .models import Feature

# Create your views heres.

    # context = {
    #     'name' : 'Paxil',
    #     'age' : 90,
    #     'nationality' : 'indian',
    # }

    # Once object are created in database of django you don't need these:
    # feature1 = Feature()
    # feature1.id = 0 
    # feature1.name = 'Wedding Website Making @NIET.'
    # feature1.isTrue = 'True'
    # feature1.details = 'We have wide range of wedding websites for all the couples of the c.'

    # feature2 = Feature()
    # feature2.id = 1
    # feature2.name = 'This is a development server.'
    # feature2.isTrue = 'True'
    # feature2.details = 'see: https://docs.djangoproject.com/en/6.1/howto/deployment/.'

    # feature3 = Feature()
    # feature3.id = 2 
    # feature3.name = ' Do not use it in a production setting..'
    # feature3.isTrue = 'False'
    # feature3.details = ' Use a production WSGI or ASGI server instead.'

    # feature4 = Feature()
    # feature4.id = 3 
    # feature4.name = 'For more information on production servers.'
   
    # feature4.details = 'We have wide range of wedding websites for all the couples of the c.'
    
    
    
    # feature5 = Feature()
    # feature5.id = 4 
    # feature5.name = 'SREYANSH DIXIT.'
    # feature5.isTrue = 'True'
    # feature5.details = 'PLEASE CONTACT AT THIS EMAIL FOR FURTHER WEB ROLES.'

    # features = [feature1, feature2, feature3, feature4, feature5]

    #Let's create another variable for database which is feature here:


def index(request):
    features = Feature.objects.all()
    return render(request ,'index.html' ,{'features' : features} ) 

def counter(request):
    text = request.POST['text']
    amount_of_words = len(text.split())
    return render(request, 'counter.html', {'amount': amount_of_words})

def register(request):

 if request.method == 'POST':
    username = request.POST['username']
    email = request.POST['email']
    password = request.POST['password']
    password2 = request.POST['password2']

    if password == password2:
       if User.objects.filter(email = email).exists():
        messages.info(request, 'Email already exist')  
        return redirect(request , 'register')
       elif User.objects.filter(username = username):
          messages.info(request , 'username alraedy in use!')
          return redirect(request , 'register')
       else:
          user = User.object.create_user(username  = username , email =email , password = password)
          user.save();
          return redirect('login')
    else : 
       messages.info(request , "Password doesn't matched")
       return render(request , 'register.html')
 return render(request , 'register.html' )