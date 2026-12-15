
from crewai import Agent, Task, Crew, Process


def calculate_trip_budget(
    destination,
    days,
    travellers,
    total_budget,
    itinerary_information
):

    # Create Budget Planning Agent
    budget_agent = Agent(
        role="Travel Budget Planning Specialist",

        goal=(
            f"Prepare a practical budget estimate for "
            f"a {days}-day trip to {destination}."
        ),

        backstory=(
            "You are an experienced travel budget planner. "
            "You estimate travel expenses and help travellers "
            "manage their money wisely."
        ),

        llm=llm,

        verbose=True
    )

    # Create budget planning task
    budget_task = Task(
        description=f"""
        Prepare a travel budget for the following trip.

        Destination: {destination}
        Duration: {days} days
        Number of travellers: {travellers}
        Total available budget: Rs. {total_budget}

        Generated itinerary:
        {itinerary_information}

        Estimate the following expenses:

        1. Transportation
        2. Accommodation
        3. Food
        4. Sightseeing and activities
        5. Shopping
        6. Miscellaneous expenses

        Instructions:

        - Provide estimated costs in Indian Rupees (INR).
        - Give a category-wise expense breakdown.
        - Show the estimated total cost.
        - Compare the estimated cost with the available budget.
        - Suggest ways to reduce expenses if necessary.
        - Clearly mention that prices are approximate
          and require current verification.
        - Do not claim that estimates are live prices.
        """,

        expected_output=(
            "A category-wise travel budget in INR, "
            "including total estimated expenses and "
            "budget-saving suggestions."
        ),

        agent=budget_agent
    )

    # Execute the agent
    crew = Crew(
        agents=[budget_agent],
        tasks=[budget_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    return result


# Test the budget agent
if __name__ == "__main__":

    result = calculate_trip_budget(
        destination="Goa",
        days=3,
        travellers=2,
        total_budget=15000,
        itinerary_information=(
            "Day 1: Beach visit and local food. "
            "Day 2: Heritage sightseeing. "
            "Day 3: Shopping and beach visit."
        )
    )

    print("\nTRIP BUDGET REPORT\n")
    print(result)
