import vk_api
from vk_api.longpoll import VkLongPoll, VkEventType

from config import TOKEN
from extensions import APIException, CurrencyConverter


vk = vk_api.VkApi(token=TOKEN)
longpoll = VkLongPoll(vk)


def send_message(user_id, message):
    """Отправляет сообщение пользователю"""

    vk.method(
        "messages.send",
        {
            "user_id": user_id,
            "message": message,
            "random_id": 0,
        },
    )


print("Бот запущен")


for event in longpoll.listen():

    if event.type == VkEventType.MESSAGE_NEW and event.to_me:

        text = event.text.lower()
        user_id = event.user_id

        if text in ("/start", "/help"):

            send_message(
                user_id,
                "Привет ✿(｡◕‿◕｡)✿\n\n"
                "Введите запрос в формате:\n"
                "<валюта> <валюта> <количество>\n\n"
                "Например:\n"
                "евро доллар 100\n\n"
                "Команда /values покажет список доступных валют <(￣︶￣)>"
            )

        elif text == "/values":

            values = "Доступные валюты:\n"

            for currency in CurrencyConverter.CURRENCIES:
                values += f"- {currency}\n"

            send_message(user_id, values)

        else:

            try:
                values = text.split()

                if len(values) != 3:
                    raise APIException(
                        "Введите запрос в формате:\n"
                        "<валюта> <валюта> <количество>"
                    )

                base, quote, amount = values

                result = CurrencyConverter.get_price(base, quote, amount)

                send_message(
                    user_id,
                    f"{amount} {base} = {result} {quote}"
                )

            except APIException as error:

                send_message(
                    user_id,
                    f"❌ Ошибка\n{error}"
                )

            except Exception:
                 send_message(
                     user_id,
                    "⚠️ Произошла внутренняя ошибка. Попробуйте позже."
                 )