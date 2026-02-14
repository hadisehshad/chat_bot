from django.shortcuts import render
from django.views import View
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

class Main(View):
    def get(self, request):

        data = {
            'type': 'receiver_function',
            'message': 'This is chat course by django',
        }
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)('django_group', data)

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
