
from crewai import Agent, Task, Crew, Process


def create_itinerary(destination, days, travellers,
                     travel_style, preferences,
                     research_information):

    # Create Itinerary Planner Agent
    itinerary_agent = Agent(
        role="Travel Itinerary Planner",

        goal=(
            f"Create a practical {days}-day travel "
            f"itinerary for {destination}."
        ),

        backstory=(
            "You are an experienced travel planner. "
            "You create realistic day-wise schedules "
            "based on traveller preferences, available "
            "time and practical travel considerations."
        ),

        llm=llm,

        verbose=True
    )

    # Create itinerary task
    itinerary_task = Task(
        description=f"""
        Create a {days}-day itinerary for {destination}.

        Number of travellers: {travellers}

        Travel style: {travel_style}

        Preferences: {preferences}

        Destination research:
        {research_information}

        Instructions:

        1. Divide the itinerary into {days} days.
        2. Include morning, afternoon and evening activities.
        3. Prioritize the user's preferences.
        4. Avoid repeating the same attractions.
        5. Keep the schedule practical.
        6. Consider reasonable travel time between places.
        7. Do not invent current opening hours or schedules.
        8. Clearly mention information that needs verification.
        """,

        expected_output=(
            f"A detailed {days}-day itinerary for "
            f"{destination}, organized day by day."
        ),

        agent=itinerary_agent
    )

    # Execute the agent
    crew = Crew(
        agents=[itinerary_agent],
        tasks=[itinerary_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    return result


# Test the itinerary agent
if __name__ == "__main__":

    result = create_itinerary(
        destination="Goa",
        days=3,
        travellers=2,
        travel_style="Relaxation",
        preferences=["Beaches", "Local Food"],
        research_information=(
            "Goa is known for its beaches, "
            "Portuguese heritage and local cuisine."
        )
    )

    print("\nGENERATED ITINERARY\n")
    print(result)
