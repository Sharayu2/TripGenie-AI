
from crewai import Agent, Task, Crew, Process

from rag.hybrid_retriever import get_travel_context


def research_destination(destination, query):

    # Get information from Hybrid RAG
    travel_data = get_travel_context(
        query=query,
        destination=destination
    )

    source = travel_data["source"]
    context = travel_data["context"]

    # Create Destination Research Agent
    destination_agent = Agent(
        role="Destination Research Specialist",

        goal=(
            f"Research {destination} and provide "
            "useful and practical travel information."
        ),

        backstory=(
            "You are an experienced travel researcher "
            "who provides clear, practical and reliable "
            "destination recommendations."
        ),

        llm=llm,

        verbose=True
    )

    # Create research task
    research_task = Task(
        description=f"""
        Research the destination: {destination}

        User's requirements:
        {query}

        Information source: {source}

        Retrieved travel guide information:
        {context if context else "No local guide information is available."}

        Instructions:

        1. If retrieved information is available,
           use it as the primary reference.

        2. If no guide information is available,
           use your general knowledge.

        3. Cover the user's requested topics.

        4. Do not invent current prices, opening hours,
           weather or transport schedules.

        5. Clearly mention when information needs
           current verification.

        6. Organize the answer using clear headings.
        """,

        expected_output=(
            "A structured destination research report "
            "with useful recommendations and practical tips."
        ),

        agent=destination_agent
    )

    # Execute CrewAI agent
    crew = Crew(
        agents=[destination_agent],
        tasks=[research_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    return result


# Test the destination research agent
if __name__ == "__main__":

    destination = input("Enter destination: ")

    query = input(
        "What information do you need? "
    )

    result = research_destination(
        destination=destination,
        query=query
    )

    print("\nDESTINATION RESEARCH REPORT\n")
    print(result)
