from dataclasses import dataclass


@dataclass(frozen=True)
class DeliveryTariffs:
    """Тарифная сетка и лимиты расчёта доставки."""

    DISTANCE_TIER_1_LIMIT: float = 10.0
    DISTANCE_TIER_1_COST: float = 200.0

    DISTANCE_TIER_2_LIMIT: float = 50.0
    DISTANCE_TIER_2_COST: float = 350.0

    DISTANCE_TIER_3_LIMIT: float = 100.0
    DISTANCE_TIER_3_COST: float = 500.0

    EXTRA_KM_RATE: float = 5.0

    WEIGHT_FREE_LIMIT: float = 1.0
    WEIGHT_TIER_1_LIMIT: float = 5.0
    WEIGHT_TIER_1_COST: float = 100.0

    WEIGHT_TIER_2_LIMIT: float = 20.0
    WEIGHT_TIER_2_COST: float = 300.0

    EXTRA_KG_RATE: float = 50.0

    TYPE_MULTIPLIERS: dict[str, float] = None
    DEFAULT_TYPE: str = "standard"

    FRAGILE_SURCHARGE: float = 150.0
    INSURANCE_RATE: float = 0.01
    MAX_INSURANCE_COST: float = 500.0
    MIN_DELIVERY_COST: float = 300.0

    def __post_init__(self):
        object.__setattr__(
            self,
            "TYPE_MULTIPLIERS",
            {
                "standard": 1.0,
                "express": 1.5,
                "same_day": 2.0,
            },
        )


DEFAULT_TARIFFS = DeliveryTariffs()