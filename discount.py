from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

# Константы порогов и размеров скидок
LOWER_LIMIT = Decimal("100")
MIDDLE_LIMIT = Decimal("500")
UPPER_LIMIT = Decimal("1000")

LOW_DISCOUNT = Decimal("5")
MIDDLE_DISCOUNT = Decimal("10")
HIGH_DISCOUNT = Decimal("15")

ZERO = Decimal("0")
HUNDRED = Decimal("100")
TWO_DECIMAL_PLACES = Decimal("0.01")


def get_positive_number(prompt):
    """Запрашивает и проверяет положительное числовое значение."""
    while True:
        user_input = input(prompt).strip().replace(",", ".")

        try:
            number = Decimal(user_input)

            if not number.is_finite() or number <= ZERO:
                print("Ошибка: значение должно быть положительным числом.")
                continue

            return number

        except InvalidOperation:
            print("Ошибка: введите корректное число.")


def calculate_discount(order_sum):
    """Определяет процент скидки в зависимости от суммы заказа."""
    if order_sum >= UPPER_LIMIT:
        return HIGH_DISCOUNT
    elif order_sum >= MIDDLE_LIMIT:
        return MIDDLE_DISCOUNT
    elif order_sum >= LOWER_LIMIT:
        return LOW_DISCOUNT
    else:
        return ZERO


def calculate_final_sum(price, quantity):
    """Рассчитывает итоговую сумму с учётом скидки."""
    order_sum = price * quantity
    discount_percent = calculate_discount(order_sum)

    discount_amount = order_sum * discount_percent / HUNDRED
    final_sum = order_sum - discount_amount

    return final_sum.quantize(
        TWO_DECIMAL_PLACES,
        rounding=ROUND_HALF_UP
    ), discount_percent


def main():
    """Основная функция программы расчёта скидок."""
    print("КАЛЬКУЛЯТОР СКИДОК")

    price = get_positive_number("Введите цену товара: ")
    quantity = get_positive_number("Введите количество: ")

    order_sum = price * quantity

    final_sum, discount_percent = calculate_final_sum(
        price,
        quantity
    )

    print(f"Сумма заказа: {order_sum:.2f} руб.")
    print(f"Скидка: {discount_percent:.0f}%")
    print(f"Сумма со скидкой: {final_sum:.2f} руб.")


if __name__ == "__main__":
    main()
