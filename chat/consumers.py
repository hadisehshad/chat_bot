from channels.generic.websocket import WebsocketConsumer


class ChatConsumer(WebsocketConsumer):
    def connect(self):
        self.accept()
        self.send('{"type":"accept", "status":"accepted"}')

        print(self.scope.get('user'))
        # print(self.scope.get('user').id)
        # print(self.scope.get('user').first_name)
        # print(self.scope.get('user').last_name)

        print(self.scope.get('session'))
        print(self.scope.get('session').get('get_me_from_the_consumer'))



    def receive(self, text_data):
        print(text_data)
        self.send('{"type": "event_arrive", "status":"received"}')

    def disconnect(self, code):
        print(code)
        print('Disconnect or stopped connection')
