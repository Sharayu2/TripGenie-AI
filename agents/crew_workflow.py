
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import MCPServerAdapter

from rag.hybrid_retriever import get_travel_context
from mcp_tools.weather_config import get_weather_server_params


# ==========================================
# 1. LLM CONFIGURATION
# ==========================================

llm = LLM(
    model="openai/gpt-4o-mini",
    temperature=0.2,
    max_tokens=16000,
    timeout=120
)


# ==========================================
# 2. GENERATE TRIP FUNCTION
# ==========================================

def generate_trip(
    start_location,
    destination,
    days,
    travellers,
    budget,
    travel_style,
    preferences
):

    # Hybrid RAG
    query = (
        f"Attractions, food, shopping, best time to visit. "
        f"Travel style: {travel_style}. "
        f"Preferences: {preferences}"
    )

    travel_data = get_travel_context(query, destination)

    context = travel_data["context"]
    source = travel_data["source"]


    # ==========================================
    # 3. CONNECT WEATHER MCP
    # ==========================================

    server_params = get_weather_server_params()

    with MCPServerAdapter(
        server_params,
        connect_timeout=60
    ) as weather_tools:

        print("Weather MCP connected!")

        # Select only the weather_forecast tool
        weather_forecast_tools = [
            tool for tool in weather_tools
            if tool.name == "weather_forecast"
        ]

        if not weather_forecast_tools:
            raise RuntimeError(
                "weather_forecast tool was not found."
            )

        print("Selected MCP tool:", weather_forecast_tools[0].name)


        # ==========================================
        # 4. CREATE FOUR AGENTS
        # ==========================================

        researcher = Agent(
            role="Destination Research Specialist",
            goal=f"Research {destination}, its attractions and weather.",
            backstory=(
                "You are an experienced travel researcher "
                "who uses travel guides and weather forecast tools."
            ),
            llm=llm,
            tools=weather_forecast_tools,
            verbose=True
        )

        planner = Agent(
            role="Travel Itinerary Planner",
            goal=f"Create a practical {days}-day itinerary.",
            backstory="You specialize in day-wise travel planning.",
            llm=llm,
            verbose=True
        )

        budgeter = Agent(
            role="Travel Budget Planner",
            goal="Prepare a category-wise trip budget.",
            backstory="You are an expert in travel expense planning.",
            llm=llm,
            verbose=True
        )

        assistant = Agent(
            role="Personal Travel Assistant",
            goal="Prepare the final complete travel plan.",
            backstory="You organize travel information into clear plans.",
            llm=llm,
            verbose=True
        )


        # ==========================================
        # 5. CREATE TASKS
        # ==========================================

        research_task = Task(
            description=f"""
            Research {destination}.

            Starting location: {start_location}
            Travel style: {travel_style}
            Preferences: {preferences}

            Information source: {source}

            Travel guide information:
            {context if context else "No local guide found. Use general LLM knowledge."}

            Research:
            - Popular attractions
            - Local food
            - Shopping places
            - Activities
            - Best time to visit

            Use the weather_forecast MCP tool to check
            the weather forecast for {destination}.

            Include weather information and explain
            how it may affect travel activities.

            If weather information is unavailable,
            clearly mention that it could not be verified.

            Do not invent current prices or opening hours.
            """,
            expected_output=(
                "A destination research report including "
                "weather forecast information."
            ),
            agent=researcher
        )


        itinerary_task = Task(
            description=f"""
            Create a {days}-day itinerary for {destination}.

            Starting location: {start_location}
            Travellers: {travellers}
            Travel style: {travel_style}
            Preferences: {preferences}

            Use the destination research from the previous task.
            Consider the reported weather conditions.

            Include morning, afternoon and evening activities.
            Create exactly {days} days.
            """,
            expected_output=f"A practical {days}-day itinerary.",
            agent=planner,
            context=[research_task]
        )


        budget_task = Task(
            description=f"""
            Prepare a budget for {destination}.

            Duration: {days} days
            Travellers: {travellers}
            Available budget: INR {budget}

            Use the research and itinerary from previous tasks.

            Estimate transportation, accommodation, food,
            activities, shopping and miscellaneous expenses.

            Show the total estimated cost and compare it
            with the available budget.

            Label all costs as estimates, not live prices.
            """,
            expected_output="A category-wise budget report in INR.",
            agent=budgeter,
            context=[research_task, itinerary_task]
        )


        final_task = Task(
            description=f"""
            Prepare a complete travel plan for {destination}.

            Combine all previous task outputs.

            Include:
            1. Destination overview
            2. Weather information
            3. Day-wise itinerary
            4. Budget breakdown
            5. Travel tips
            6. Information requiring verification

            Make the final report organized and easy to read.
            """,
            expected_output="A complete and organized travel plan.",
            agent=assistant,
            context=[research_task, itinerary_task, budget_task]
        )


        # ==========================================
        # 6. CREATE AND EXECUTE CREW
        # ==========================================

        trip_crew = Crew(
            agents=[
                researcher,
                planner,
                budgeter,
                assistant
            ],
            tasks=[
                research_task,
                itinerary_task,
                budget_task,
                final_task
            ],
            process=Process.sequential,
            verbose=True
        )

        result = trip_crew.kickoff()

        return result


# ==========================================
# 7. TEST THE WORKFLOW
# ==========================================

if __name__ == "__main__":

    result = generate_trip(
        start_location="Pune",
        destination="Goa",
        days=3,
        travellers=2,
        budget=15000,
        travel_style="Relaxation",
        preferences=["Beaches", "Local Food"]
    )

    print("\n========== YOUR FINAL TRIP PLAN ==========\n")
    print(result)
