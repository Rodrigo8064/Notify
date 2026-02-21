from ninja import Router
from http import HTTPStatus
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from services.callmebot import CallMeBot
from .schema import OrderSchema
from .models import Webhook
from .messages import outflow_message


router = Router()


@router.post(path='/')
def webhook_order(request, order: OrderSchema):
    event_data = order.model_dump()
    event_data['timestamp'] = order.timestamp.strftime('%d/%m/%Y %H:%M:%S')

    Webhook.objects.create(
        event_type=order.event_type,
        event=event_data
    )

    product_name = order.product
    quantity = order.quantity
    product_cost_price = order.product_cost_price
    product_selling_price = order.product_selling_price
    total_value = product_selling_price * quantity
    profit_value = total_value - (product_cost_price * quantity)

    message = outflow_message.format(
        product_name,
        quantity,
        total_value,
        profit_value
    )
    callmebot = CallMeBot()
    callmebot.send_message(message)

    event_data['total_value'] = total_value
    event_data['profit_value'] = profit_value
    send_mail(
        subject='Nova saida SGE',
        message='',
        from_email=f'SGE <{settings.EMAIL_HOST_USER}>',
        recipient_list=[settings.EMAIL_ADMIN_RECEIVER],
        html_message=render_to_string('outflow.html', event_data),
        fail_silently=False,
    )

    return {HTTPStatus.OK: 'Salvo'}
