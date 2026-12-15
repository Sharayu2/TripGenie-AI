
import streamlit as st
from guardrails.validation import TravelRequest
from pydantic import ValidationError

from agents.crew_workflow import generate_trip


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="TripGenie AI | Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #F7F8F3;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #173F35;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* Main headings */
.main-title {
    font-family: 'Playfair Display', serif;
    font-size: 42px;
    font-weight: 700;
    color: #173F35;
    margin-bottom: 5px;
}

.subtitle {
    color: #68776F;
    font-size: 16px;
    margin-bottom: 25px;
}

/* Hero */
.hero {
    background: linear-gradient(120deg, #173F35, #326B54);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 28px;
}

.hero h2 {
    font-family: 'Playfair Display', serif;
    font-size: 29px;
    color: white;
}

.hero p {
    color: #E2EEE7;
    font-size: 15px;
}

/* Cards */
.info-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E7EBE4;
    margin-bottom: 15px;
}

.info-card h3 {
    color: #173F35;
    font-size: 18px;
    margin-bottom: 8px;
}

.info-card p {
    color: #68776F;
    font-size: 14px;
}

/* Buttons */
.stButton > button {
    background-color: #245B46;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 12px 20px;
    font-weight: 600;
    width: 100%;
    transition: 0.2s;
}

.stButton > button:hover {
    background-color: #173F35;
    color: white;
    border: none;
}

/* Form */
[data-testid="stForm"] {
    background: white;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #E7EBE4;
}

h1, h2, h3 {
    color: #173F35;
}

label {
    color: #344C40 !important;
    font-weight: 600 !important;
}

hr {
    border-color: #E5EAE3;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# ✈️ TripGenie AI")
    st.markdown("### Your Personal Travel Companion")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["🏠 Plan a Trip", "📖 About TripGenie"]
    )

    st.divider()

    st.markdown("### 🌍 Explore More")
    st.caption(
        "Discover places, experiences and unforgettable journeys."
    )

    st.markdown("---")
    st.caption("Powered by AI • Built with CrewAI")


# ==========================================
# HOME PAGE
# ==========================================

if page == "🏠 Plan a Trip":

    st.markdown(
        '<div class="main-title">Plan Your Next Adventure</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Tell us your travel preferences. '
        'Let AI create a journey worth remembering.</div>',
        unsafe_allow_html=True
    )

    # Hero section
    st.markdown("""
    <div class="hero">
        <h2>Where would you like to go? 🌿</h2>
        <p>Discover new destinations and create personalized travel itineraries
        with your AI travel assistant.</p>
    </div>
    """, unsafe_allow_html=True)


    # ======================================
    # TRAVEL INPUT FORM
    # ======================================

    st.subheader("✈️ Your Travel Preferences")

    with st.form("travel_form"):

        col1, col2 = st.columns(2)

        with col1:

            start_location = st.text_input(
                "Starting Location",
                placeholder="e.g. Pune"
            )

            destination = st.text_input(
                "Destination",
                placeholder="e.g. Goa"
            )

            days = st.number_input(
                "Number of Days",
                min_value=1,
                max_value=30,
                value=3
            )

        with col2:

            travellers = st.number_input(
                "Number of Travellers",
                min_value=1,
                max_value=20,
                value=2
            )

            budget = st.number_input(
                "Total Budget (₹)",
                min_value=1000,
                max_value=1000000,
                value=15000,
                step=1000
            )

            travel_style = st.selectbox(
                "Travel Style",
                [
                    "Relaxation",
                    "Adventure",
                    "Nature & Wildlife",
                    "Food & Culture",
                    "Sightseeing",
                    "Mixed Experience"
                ]
            )

        st.markdown("#### What interests you?")

        preferences = st.multiselect(
            "Choose your interests",
            [
                "Beaches",
                "Mountains",
                "Historical Places",
                "Local Food",
                "Shopping",
                "Adventure Activities",
                "Nature",
                "Nightlife"
            ],
            default=["Beaches", "Local Food"]
        )

        submitted = st.form_submit_button(
            "✨ Generate My Travel Plan",
            use_container_width=True
        )


    # ======================================
    # VALIDATION AND CREWAI EXECUTION
    # ======================================

    if submitted:

        # Clear previous result
        st.session_state.pop("trip_result", None)
        st.session_state.pop("trip_input", None)

        try:

            # Validate user inputs using Pydantic
            travel_request = TravelRequest(
                start_location=start_location,
                destination=destination,
                days=days,
                travellers=travellers,
                budget=budget,
                travel_style=travel_style,
                preferences=preferences
            )

            validated_data = travel_request.model_dump()

            # Save validated inputs
            st.session_state["trip_input"] = validated_data

            st.success(
                "Your travel details have been validated successfully!"
            )

            # Run CrewAI workflow
            with st.spinner(
                "🤖 TripGenie AI is researching your destination "
                "and preparing your travel plan. Please wait..."
            ):

                result = generate_trip(
                    start_location=validated_data["start_location"],
                    destination=validated_data["destination"],
                    days=validated_data["days"],
                    travellers=validated_data["travellers"],
                    budget=validated_data["budget"],
                    travel_style=validated_data["travel_style"],
                    preferences=validated_data["preferences"]
                )

            # Save generated result
            st.session_state["trip_result"] = str(result)

            st.success("Your AI travel plan is ready! 🎉")

        except ValidationError as e:

            st.error("Please correct the following travel details:")

            for error in e.errors():

                field = error["loc"][0]
                message = error["msg"]

                st.warning(f"{field}: {message}")

        except Exception as e:

            st.error(
                "Something went wrong while generating your travel plan."
            )

            st.exception(e)


    # ======================================
    # DISPLAY GENERATED TRAVEL PLAN
    # ======================================

    if st.session_state.get("trip_result"):

        trip = st.session_state["trip_input"]
        result = st.session_state["trip_result"]

        st.divider()

        st.markdown("## 🌴 Your AI-Generated Travel Plan")

        st.success(
            f"Your personalized trip to {trip['destination']} "
            f"from {trip['start_location']} is ready!"
        )

        # KPI cards
        c1, c2, c3 = st.columns(3)

        with c1:

            st.markdown(f"""
            <div class="info-card">
                <h3>📅 Duration</h3>
                <h2>{trip['days']} Days</h2>
            </div>
            """, unsafe_allow_html=True)

        with c2:

            st.markdown(f"""
            <div class="info-card">
                <h3>👥 Travellers</h3>
                <h2>{trip['travellers']}</h2>
            </div>
            """, unsafe_allow_html=True)

        with c3:

            st.markdown(f"""
            <div class="info-card">
                <h3>💰 Total Budget</h3>
                <h2>₹{trip['budget']:,}</h2>
            </div>
            """, unsafe_allow_html=True)

        st.divider()

        # Display actual CrewAI output
        st.markdown("### 🗓️ Your Complete Travel Itinerary")

        st.markdown(result)


# ==========================================
# ABOUT PAGE
# ==========================================

elif page == "📖 About TripGenie":

    st.markdown(
        '<div class="main-title">About TripGenie AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Intelligent travel planning powered by multiple AI agents.</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="info-card">
        <h3>🌍 What is TripGenie AI?</h3>
        <p>TripGenie is an AI-powered travel planning application
        that creates personalized itineraries based on destination,
        budget, duration and user interests.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🤖 Our AI Agents")

    agents = [
        ("🔍 Destination Research Agent",
         "Researches destinations, attractions and activities."),

        ("🗓️ Itinerary Planner Agent",
         "Creates structured day-wise travel plans."),

        ("💰 Budget Planning Agent",
         "Estimates accommodation, food and transportation expenses."),

        ("🧳 Travel Assistant Agent",
         "Combines agent outputs into a complete travel plan.")
    ]

    for title, description in agents:

        st.markdown(f"""
        <div class="info-card">
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 🛠️ Technology Stack")

    st.write(
        "Python • Streamlit • CrewAI • LangChain • "
        "ChromaDB • OpenAI • Hybrid RAG • MCP • Pydantic"
    )
