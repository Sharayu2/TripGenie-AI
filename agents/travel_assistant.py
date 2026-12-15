
from crewai import Agent, Task, Crew, Process


def create_final_travel_plan(
    destination,
    days,
    travellers,
    research_information,
    itinerary_information,
    budget_information
):

    # Create Travel Assistant Agent
    travel_assistant = Agent(
        role="Personal Travel Assistant",

        goal=(
            "Prepare a complete, organized and useful "
            "travel plan by combining research, itinerary "
            "and budget information."
        ),

        backstory=(
            "You are a professional travel assistant. "
            "You specialize in organizing travel information "
            "into clear, practical and easy-to-follow plans."
        ),

        llm=llm,

        verbose=True
    )

    # Create final travel planning task
    final_task = Task(
        description=f"""
        Prepare the final travel plan.

        Destination: {destination}
        Duration: {days} days
        Travellers: {travellers}

        DESTINATION RESEARCH:
        {research_information}

        DAY-WISE ITINERARY:
        {itinerary_information}

        BUDGET BREAKDOWN:
        {budget_information}

        Instructions:

        1. Start with a short destination introduction.
        2. Include important travel recommendations.
        3. Present the day-wise itinerary.
        4. Include the complete budget breakdown.
        5. Add useful travel tips.
        6. Highlight any information requiring verification.
        7. Avoid repeating information unnecessarily.
        8. Use clear headings and readable formatting.
        """,

        expected_output=(
            "A complete travel plan containing destination "
            "research, day-wise itinerary, budget breakdown "
            "and practical travel tips."
        ),

        agent=travel_assistant
    )

    # Execute the agent
    crew = Crew(
        agents=[travel_assistant],
        tasks=[final_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    return result
