from ninja import NinjaAPI


api = NinjaAPI()

api.add_router('/webhooks/order', 'webhooks.api.router')