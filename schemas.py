from typing import Literal
from pydantic import BaseModel, Field, model_validator


class ListingAnalysis(BaseModel):

    year: str | None
    price_raw: str | None
    price_inr: int | None
    location: str | None

    condition: Literal[
        "new",
        "good",
        "fair",
        "needs_repair"
    ] | None

    missing_fields: list[
        Literal["year", "price", "location", "condition"]
    ]

    completeness_score: int = Field(ge=0, le=100)

    is_relevant_listing: bool

    @model_validator(mode="after")
    def validate_listing(self):

        if not self.is_relevant_listing:

            if (
                any([
                    self.year is not None,
                    self.price_raw is not None,
                    self.price_inr is not None,
                    self.location is not None,
                    self.condition is not None
                ])
                or set(self.missing_fields)
                != {"year", "price", "location", "condition"}
                or len(self.missing_fields) != 4
                or self.completeness_score != 0
            ):
                raise ValueError("Invalid irrelevant listing response.")

            return self

        # Identify missing fields
        expected_missing = []

        if self.year is None:
            expected_missing.append("year")

        if self.price_raw is None:
            expected_missing.append("price")

        if self.location is None:
            expected_missing.append("location")

        if self.condition is None:
            expected_missing.append("condition")

        expected_score = 100 - (len(expected_missing) * 25)

        if (
            set(self.missing_fields) != set(expected_missing)
            or len(self.missing_fields) != len(expected_missing)
        ):
            raise ValueError("Incorrect missing_fields.")

        if self.completeness_score != expected_score:
            raise ValueError("Incorrect completeness_score.")

        return self