
from pydantic import BaseModel, Field, field_validator
from typing import List


class TravelRequest(BaseModel):

    start_location: str = Field(
        min_length=2,
        max_length=100
    )

    destination: str = Field(
        min_length=2,
        max_length=100
    )

    days: int = Field(
        ge=1,
        le=30
    )

    travellers: int = Field(
        ge=1,
        le=20
    )

    budget: float = Field(
        gt=0
    )

    travel_style: str

    preferences: List[str] = Field(
        min_length=1
    )

    @field_validator("start_location", "destination")
    @classmethod
    def validate_location(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Location cannot be empty.")

        return value

    @field_validator("travel_style")
    @classmethod
    def validate_travel_style(cls, value):
        allowed_styles = [
            "Relaxation",
            "Adventure",
            "Nature & Wildlife",
            "Food & Culture",
            "Sightseeing",
            "Mixed Experience"
        ]

        if value not in allowed_styles:
            raise ValueError("Invalid travel style.")

        return value
