from django.contrib import admin
from . models import Message
# Register your models here.


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('from_how', 'to_how', 'message', 'created_at', 'has_been_seen')