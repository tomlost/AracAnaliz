from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class Listing:
    """Bir araç ilanını temsil eder."""

    #
    # Arama sonuçlarından gelen bilgiler
    #

    title: str
    price: int
    url: str

    #
    # Kimlik
    #

    listing_id: str | None = None

    #
    # Araç bilgileri
    #

    brand: str | None = None
    model: str | None = None
    package: str | None = None

    year: int | None = None
    km: int | None = None

    fuel: str | None = None
    transmission: str |None = None
    traction: str | None = None

    engine: str | None = None
    engine_power: str | None = None

    #
    # Konum
    #

    city: str | None = None
    district: str | None = None

    #
    # Hasar
    #

    damage_record: str | None = None
    tramer: int | None = None

    paint_count: int | None = None
    changed_count: int | None = None

    #
    # İlan
    #

    seller: str | None = None
    description: str | None = None

    images: list[str] = field(default_factory=list)

    #
    # Analiz
    #

    expected_price: int | None = None
    score: float | None = None
    duplicate_score: float | None = None

    #
    # Metadata
    #

    created_at: datetime = field(default_factory=datetime.now)

    def to_dict(self) -> dict:

        return {
            "listing_id": self.listing_id,
            "title": self.title,
            "price": self.price,
            "url": self.url,
            "brand": self.brand,
            "model": self.model,
            "package": self.package,
            "year": self.year,
            "km": self.km,
            "fuel": self.fuel,
            "transmission": self.transmission,
            "traction": self.traction,
            "engine": self.engine,
            "engine_power": self.engine_power,
            "city": self.city,
            "district": self.district,
            "damage_record": self.damage_record,
            "tramer": self.tramer,
            "paint_count": self.paint_count,
            "changed_count": self.changed_count,
            "seller": self.seller,
            "description": self.description,
            "images": self.images,
            "expected_price": self.expected_price,
            "score": self.score,
            "duplicate_score": self.duplicate_score,
            "created_at": self.created_at.isoformat(),
        }