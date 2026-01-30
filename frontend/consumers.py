import json
from channels.generic.websocket import AsyncWebsocketConsumer


class PaymentsConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.group_name = 'payments'
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data=None, bytes_data=None):
        # This consumer is primarily server->client for payment events.
        # Echo back any received message for debugging.
        if text_data:
            await self.send(text_data=json.dumps({'echo': text_data}))

    async def payment_created(self, event):
        # event will contain payment details; forward to client
        await self.send(text_data=json.dumps(event))
