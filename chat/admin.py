from django.contrib import admin
from . models import Message, UserChannel
# Register your models here.


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('from_who', 'to_who', 'message', 'created_at', 'has_been_seen')

@admin.register(UserChannel)
class UserChannelAdmin(admin.ModelAdmin):
    list_display = ('user', 'channel_name')