from typing import Any, Optional
from config import DEFAULT_TARIFFS, DeliveryTariffs


def validate_delivery_data(data: Any) -> bool:
    """Проверяет корректность входного словаря с параметрами доставки."""
    if not isinstance(data, dict):
        return False

    for field in ("distance", "weight"):
        if field not in data:
            return False
        value = data[field]
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            return False

    return True


def _calculate_distance_cost(distance: float, tariffs: DeliveryTariffs) -> float:
    """Рассчитывает базовую стоимость по расстоянию."""
    if distance <= tariffs.DISTANCE_TIER_1_LIMIT:
        return tariffs.DISTANCE_TIER_1_COST
    if distance <= tariffs.DISTANCE_TIER_2_LIMIT:
        return tariffs.DISTANCE_TIER_2_COST
    if distance <= tariffs.DISTANCE_TIER_3_LIMIT:
        return tariffs.DISTANCE_TIER_3_COST

    extra_km = distance - tariffs.DISTANCE_TIER_3_LIMIT
    return tariffs.DISTANCE_TIER_3_COST + extra_km * tariffs.EXTRA_KM_RATE


def _calculate_weight_surcharge(weight: float, tariffs: DeliveryTariffs) -> float:
    """Рассчитывает надбавку за вес груза."""
    if weight <= tariffs.WEIGHT_FREE_LIMIT:
        return 0.0
    if weight <= tariffs.WEIGHT_TIER_1_LIMIT:
        return tariffs.WEIGHT_TIER_1_COST
    if weight <= tariffs.WEIGHT_TIER_2_LIMIT:
        return tariffs.WEIGHT_TIER_2_COST

    extra_kg = weight - tariffs.WEIGHT_TIER_2_LIMIT
    return tariffs.WEIGHT_TIER_2_COST + extra_kg * tariffs.EXTRA_KG_RATE


def _calculate_insurance(declared_value: float, tariffs: DeliveryTariffs) -> float:
    """Рассчитывает стоимость страховки с учётом максимального лимита."""
    if not isinstance(declared_value, (int, float)) or isinstance(declared_value, bool):
        return 0.0
    if declared_value <= 0:
        return 0.0

    insurance = declared_value * tariffs.INSURANCE_RATE
    return min(insurance, tariffs.MAX_INSURANCE_COST)


def calc_delivery(
    data: dict[str, Any], tariffs: DeliveryTariffs = DEFAULT_TARIFFS
) -> Optional[float]:
    """
    Рассчитывает итоговую стоимость доставки.
    Возвращает сумму в рублях (округлённую до 2 знаков) или None при ошибке валидации.
    """
    if not validate_delivery_data(data):
        return None

    base_cost = _calculate_distance_cost(data["distance"], tariffs)
    weight_cost = _calculate_weight_surcharge(data["weight"], tariffs)

    delivery_type = data.get("type", tariffs.DEFAULT_TYPE)
    multiplier = tariffs.TYPE_MULTIPLIERS.get(
        delivery_type, tariffs.TYPE_MULTIPLIERS[tariffs.DEFAULT_TYPE]
    )

    total = (base_cost + weight_cost) * multiplier

    if data.get("fragile") is True:
        total += tariffs.FRAGILE_SURCHARGE

    total += _calculate_insurance(data.get("value", 0), tariffs)
    total = max(total, tariffs.MIN_DELIVERY_COST)

    return round(total, 2)


def calculate(data: dict[str, Any]) -> Optional[float]:
    """Алиас для обратной совместимости."""
    return calc_delivery(data)


def format_result(cost: Optional[float]) -> str:
    """Форматирует результат расчёта для вывода."""
    if cost is None:
        return "error: invalid input"
    return f"{cost} rub"