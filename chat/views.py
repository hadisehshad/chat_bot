from django.shortcuts import render
from django.views import View


class Main(View):
    def get(self, request):
        request.session['get_me_from_the_consumer'] = 'this is python'
        return render(request, 'chat/main.html')


class Login(View):
    def get(self, request):
        return render(request, 'chat/login.html')


class Register(View):
    def get(self, request):
        return render(request, 'chat/register.html')


class Logout(View):
    def get(self, request):
        pass
        # run operators



class Home(View):
    def get(self, request):
        return render(request, 'chat/home.html')


class ChatPerson(View):
    def get(self, request):
        return render(request, 'chat/chat_person.html')
