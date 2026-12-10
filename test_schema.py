
from schemas import ListingAnalysis

# Test 1: Complete machinery listing
listing = ListingAnalysis(
    year="2019",
    price_raw="12.5 Lakhs",
    price_inr=1250000,
    location="Ludhiana",
    condition="good",
    missing_fields=[],
    completeness_score=100,
    is_relevant_listing=True
)

print("Test 1: Valid listing")
print(listing.model_dump_json(indent=4))


# Test 2: Incomplete machinery listing
listing2 = ListingAnalysis(
    year=None,
    price_raw=None,
    price_inr=None,
    location="Mohali",
    condition=None,
    missing_fields=["year", "price", "condition"],
    completeness_score=25,
    is_relevant_listing=True
)

print("\nTest 2: Incomplete listing")
print(listing2.model_dump_json(indent=4))


# Test 3: Invalid completeness score
try:
    invalid_listing = ListingAnalysis(
        year="2019",
        price_raw="12.5 Lakhs",
        price_inr=1250000,
        location="Ludhiana",
        condition="good",
        missing_fields=[],
        completeness_score=150,
        is_relevant_listing=True
    )
except Exception as e:
    print("\nTest 3: Validation caught an error!")
    print(e)
