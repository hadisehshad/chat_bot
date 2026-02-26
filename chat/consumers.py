from channels.generic.websocket import WebsocketConsumer
from asgiref.sync import async_to_sync
import json
from .models import Message, UserChannel
from django.contrib.auth.models import User


class ChatConsumer(WebsocketConsumer):
    def connect(self):

        user = self.scope.get('user')

        if user.is_anonymous:
            return

        UserChannel.objects.update_or_create(
            user=user,
            defaults={'channel_name': self.channel_name}
        )

        self.accept()

        try:
            user_channel = UserChannel.objects.get(user=self.scope.get('user'))
            user_channel.channel_name = self.channel_name
            user_channel.save()

        except:
            user_channel = UserChannel()
            user_channel.user = self.scope.get('user')
            user_channel.channel_name = self.channel_name
            user_channel.save()

        self.person_id = self.scope.get('url_route').get('kwargs').get('id')

    def receive(self, text_data):
        text_data = json.loads(text_data)

        user = self.scope.get('user')
        if user.is_anonymous:
            return

        other_user = User.objects.get(id=self.person_id)

        if text_data.get('type') == 'new_message':

            new_message = Message()
            new_message.from_who = self.scope.get('user')
            new_message.to_who = User.objects.get(id=self.person_id)
            new_message.message = text_data.get('message')
            new_message.has_been_seen = False
            new_message.save()

            try:
                user_channel_name = UserChannel.objects.get(user=other_user)

                data = {
                    'type': 'receiver_function',
                    'type_of_data': 'new_message',
                    'message': new_message.message,
                    'created_at': new_message.created_at.strftime("%Y-%m-%d %H:%M:%S"),
                }

                async_to_sync(self.channel_layer.send)(
                    user_channel_name.channel_name,
                    data
                )

            except UserChannel.DoesNotExist:
                print("User is not connected")
            except Exception as e:
                print("Other error:", e)


        elif text_data.get('type') == "i_have_seen_the_messages":

            user = self.scope.get('user')

            if user.is_anonymous:
                return

            Message.objects.filter(
                from_who=other_user,
                to_who=user,
                has_been_seen=False
            ).update(has_been_seen=True)

            try:
                user_channel_name = UserChannel.objects.get(user=other_user)

                data = {
                    'type': 'receiver_function',
                    'type_of_data': 'the_message_have_been_seen_from_the_other',
                }

                async_to_sync(self.channel_layer.send)(
                    user_channel_name.channel_name,
                    data
                )

            except UserChannel.DoesNotExist:
                pass


        # elif text_data.get('type') == "i_have_seen_the_messages":
        #     try:
        #         user_channel_name = UserChannel.objects.get(user=other_user)
        #         data = {
        #             'type': 'receiver_function',
        #             'type_of_data': 'the_message_has_been_seen_from_the_other',
        #         }
        #         async_to_sync(self.channel_layer.send)(user_channel_name.channel_name, data)
        #
        #     except:
        #         pass

    def receiver_function(self, the_data_that_will_come_from_layer):
        data = json.dumps(the_data_that_will_come_from_layer)
        self.send(data)
