
from guardrails.validation import TravelRequest

request = TravelRequest(
    start_location="Pune",
    destination="Goa",
    days=3,
    travellers=2,
    budget=15000,
    travel_style="Relaxation",
    preferences=["Beaches", "Local Food"]
)

print("Travel request validated successfully!")
print(request.model_dump())
