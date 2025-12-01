"""
FitTrack - Streamlit Frontend
A personal fitness and nutrition tracking app with AI insights.
"""
import streamlit as st
import requests
from datetime import datetime, date
from pathlib import Path

# Configuration
API_BASE_URL = "http://localhost:8000/api"

# Theme colors - Minimalist Fitness Theme
THEME = {
    "primary": "#667eea",      # Electric blue-purple
    "secondary": "#764ba2",    # Deep purple
    "accent": "#48D1CC",       # Teal accent
    "success": "#20B2AA",      # Light sea green
    "warning": "#FF8E53",      # Coral orange
    "calories": "#FF6B6B",     # Soft red for calories
    "protein": "#20B2AA",      # Teal for protein
    "carbs": "#FFB347",        # Orange for carbs
    "fat": "#DDA0DD",          # Plum for fat
    "dark": "#1a1a2e",         # Dark background
    "light": "#f8f9fa",        # Light text
}

# Get the directory where app.py is located
APP_DIR = Path(__file__).parent

st.set_page_config(
    page_title="FitTrack",
    page_icon="🏋️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for fitness theme
st.markdown(f"""
<style>
    /* Main theme colors */
    :root {{
        --primary: {THEME['primary']};
        --secondary: {THEME['secondary']};
        --accent: {THEME['accent']};
    }}

    /* Sidebar styling */
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, {THEME['dark']} 0%, #16213e 100%);
    }}

    /* Fix sidebar text visibility - make all text white/light */
    [data-testid="stSidebar"] * {{
        color: {THEME['light']} !important;
    }}

    [data-testid="stSidebar"] .stRadio label {{
        color: white !important;
    }}

    [data-testid="stSidebar"] .stRadio label p {{
        color: white !important;
    }}

    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label {{
        color: white !important;
        background-color: rgba(255,255,255,0.05);
        border-radius: 8px;
        margin: 4px 0;
        padding: 8px 12px;
        transition: background-color 0.2s;
    }}

    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label:hover {{
        background-color: rgba(255,255,255,0.1);
    }}

    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label span {{
        color: white !important;
    }}

    [data-testid="stSidebar"] .stRadio div[role="radiogroup"] label[data-checked="true"] {{
        background-color: {THEME['primary']}50;
        border-left: 3px solid {THEME['accent']};
    }}

    /* Header styling */
    .main-header {{
        background: linear-gradient(135deg, {THEME['primary']} 0%, {THEME['secondary']} 100%);
        padding: 1.5rem 2rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        color: white;
        box-shadow: 0 4px 20px {THEME['primary']}40;
    }}

    .main-header h1 {{
        margin: 0;
        font-weight: 700;
        font-size: 2rem;
        letter-spacing: -0.5px;
    }}

    .main-header p {{
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
        font-size: 1rem;
    }}

    /* Stat cards */
    .stat-card {{
        background: linear-gradient(135deg, {THEME['primary']}15 0%, {THEME['secondary']}15 100%);
        border: 1px solid {THEME['primary']}30;
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        transition: transform 0.2s, box-shadow 0.2s;
    }}

    .stat-card:hover {{
        transform: translateY(-3px);
        box-shadow: 0 8px 30px {THEME['primary']}25;
    }}

    .stat-value {{
        font-size: 2.2rem;
        font-weight: 700;
        background: linear-gradient(135deg, {THEME['primary']}, {THEME['secondary']});
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }}

    .stat-label {{
        font-size: 0.8rem;
        color: #888;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-top: 0.5rem;
        font-weight: 600;
    }}

    /* Macro colors */
    .calories-value {{ color: {THEME['calories']} !important; -webkit-text-fill-color: {THEME['calories']} !important; }}
    .protein-value {{ color: {THEME['protein']} !important; -webkit-text-fill-color: {THEME['protein']} !important; }}
    .carbs-value {{ color: {THEME['carbs']} !important; -webkit-text-fill-color: {THEME['carbs']} !important; }}
    .fat-value {{ color: {THEME['fat']} !important; -webkit-text-fill-color: {THEME['fat']} !important; }}

    /* Button styling */
    .stButton > button {{
        background: linear-gradient(135deg, {THEME['primary']} 0%, {THEME['secondary']} 100%);
        color: white;
        border: none;
        border-radius: 10px;
        font-weight: 600;
        letter-spacing: 0.5px;
        padding: 0.6rem 1.5rem;
        transition: all 0.3s;
    }}

    .stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 20px {THEME['primary']}50;
    }}

    /* Form inputs */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {{
        font-size: 16px;
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        transition: border-color 0.3s, box-shadow 0.3s;
    }}

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {{
        border-color: {THEME['primary']};
        box-shadow: 0 0 0 3px {THEME['primary']}20;
    }}

    /* Section headers */
    .section-header {{
        display: flex;
        align-items: center;
        gap: 0.75rem;
        margin: 1.5rem 0 1rem 0;
        padding-bottom: 0.75rem;
        border-bottom: 3px solid {THEME['primary']};
    }}

    /* Activity cards */
    .activity-card {{
        background: white;
        border-radius: 12px;
        padding: 1rem 1.25rem;
        margin-bottom: 0.75rem;
        border-left: 4px solid {THEME['primary']};
        box-shadow: 0 2px 10px rgba(0,0,0,0.06);
        transition: all 0.2s;
    }}

    .activity-card:hover {{
        box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        transform: translateX(4px);
    }}

    /* Logo/brand in sidebar */
    .sidebar-brand {{
        padding: 1rem 0 1.5rem 0;
        text-align: center;
        border-bottom: 1px solid rgba(255,255,255,0.1);
        margin-bottom: 1rem;
    }}

    .sidebar-brand h2 {{
        color: white;
        font-size: 1.6rem;
        font-weight: 700;
        margin: 0;
        background: linear-gradient(135deg, {THEME['accent']}, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }}

    .sidebar-brand p {{
        color: rgba(255,255,255,0.6);
        font-size: 0.85rem;
        margin: 0.25rem 0 0 0;
    }}

    /* Metric improvements */
    [data-testid="stMetricValue"] {{
        font-weight: 700;
        font-size: 1.8rem;
    }}

    /* Info boxes */
    .stAlert {{
        border-radius: 12px;
    }}

    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px;
    }}

    .stTabs [data-baseweb="tab"] {{
        border-radius: 8px 8px 0 0;
        padding: 10px 20px;
    }}

    /* Icon preview cards */
    .icon-preview {{
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        border: 2px solid transparent;
        transition: all 0.3s;
        cursor: pointer;
    }}

    .icon-preview:hover {{
        border-color: {THEME['primary']};
        box-shadow: 0 8px 30px {THEME['primary']}30;
    }}

    .icon-preview img {{
        width: 80px;
        height: 80px;
        margin-bottom: 1rem;
    }}

    .icon-preview h4 {{
        margin: 0;
        color: {THEME['dark']};
    }}

    .icon-preview p {{
        margin: 0.5rem 0 0 0;
        color: #666;
        font-size: 0.9rem;
    }}

    /* Hide Streamlit branding */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
</style>
""", unsafe_allow_html=True)


def api_request(method: str, endpoint: str, data: dict = None):
    """Make an API request to the backend."""
    url = f"{API_BASE_URL}{endpoint}"
    try:
        if method == "GET":
            response = requests.get(url, params=data)
        elif method == "POST":
            response = requests.post(url, json=data)
        elif method == "DELETE":
            response = requests.delete(url)
        else:
            return None

        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to API. Make sure the backend is running.")
        return None
    except requests.exceptions.RequestException as e:
        st.error(f"API Error: {e}")
        return None


def render_stat_card(value, label, color_class=""):
    """Render a styled stat card."""
    return f"""
    <div class="stat-card">
        <div class="stat-value {color_class}">{value}</div>
        <div class="stat-label">{label}</div>
    </div>
    """


# Sidebar navigation with brand
st.sidebar.markdown("""
<div class="sidebar-brand">
    <h2>FitTrack</h2>
    <p>AI-Powered Fitness</p>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "Navigate",
    ["Dashboard", "Log Meal", "Log Workout", "Profile", "History", "AI Insights", "Settings"],
    label_visibility="collapsed"
)

# Dashboard page
if page == "Dashboard":
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>Dashboard</h1>
        <p>Your fitness journey at a glance</p>
    </div>
    """, unsafe_allow_html=True)

    # Quick stats from last 7 days
    meals = api_request("GET", "/meals", {"days": 7})
    workouts = api_request("GET", "/workouts", {"days": 7})

    if meals is not None and workouts is not None:
        total_calories = sum(m.get("calories") or 0 for m in meals)
        total_protein = sum(m.get("protein") or 0 for m in meals)
        total_carbs = sum(m.get("carbs") or 0 for m in meals)
        total_fat = sum(m.get("fat") or 0 for m in meals)
        total_workouts = len(workouts)
        calories_burned = sum(w.get("calories_burned") or 0 for w in workouts)

        # Stat cards
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown(render_stat_card(f"{total_calories:,}", "Calories (7d)", "calories-value"), unsafe_allow_html=True)
        with col2:
            st.markdown(render_stat_card(f"{total_protein:.0f}g", "Protein (7d)", "protein-value"), unsafe_allow_html=True)
        with col3:
            st.markdown(render_stat_card(f"{total_workouts}", "Workouts (7d)", ""), unsafe_allow_html=True)
        with col4:
            st.markdown(render_stat_card(f"{calories_burned:,}", "Burned (7d)", "calories-value"), unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Recent activity
        col1, col2 = st.columns(2)

        with col1:
            st.markdown('<div class="section-header"><h3>Recent Meals</h3></div>', unsafe_allow_html=True)
            if meals:
                for meal in meals[:5]:
                    desc = meal['description'][:50] + "..." if len(meal['description']) > 50 else meal['description']
                    cals = meal.get('calories', '?')
                    st.markdown(f"""
                    <div class="activity-card">
                        <strong>{desc}</strong><br>
                        <span style="color: {THEME['calories']}; font-weight: 600;">{cals} cal</span>
                        <span style="color: #999;"> | {meal['logged_at'][:10]}</span>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("No meals logged yet. Start tracking!")

        with col2:
            st.markdown('<div class="section-header"><h3>Recent Workouts</h3></div>', unsafe_allow_html=True)
            if workouts:
                for workout in workouts[:5]:
                    desc = workout['description'][:50] + "..." if len(workout['description']) > 50 else workout['description']
                    mins = workout.get('duration_minutes', '?')
                    st.markdown(f"""
                    <div class="activity-card">
                        <strong>{desc}</strong><br>
                        <span style="color: {THEME['primary']}; font-weight: 600;">{mins} min</span>
                        <span style="color: #999;"> | {workout['logged_at'][:10]}</span>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("No workouts logged yet. Let's get moving!")

# Log Meal page
elif page == "Log Meal":
    st.markdown("""
    <div class="main-header">
        <h1>Log a Meal</h1>
        <p>Describe your meal and AI will handle the rest</p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("meal_form"):
        description = st.text_area(
            "What did you eat?",
            placeholder="e.g., Chicken sandwich with fries and a diet coke",
            height=100
        )

        col1, col2 = st.columns(2)
        with col1:
            meal_type = st.selectbox(
                "Meal type (optional)",
                ["Auto-detect", "Breakfast", "Lunch", "Dinner", "Snack"]
            )
        with col2:
            log_date = st.date_input("Date", value=date.today())

        notes = st.text_input("Notes (optional)")

        submitted = st.form_submit_button("Log Meal", type="primary", use_container_width=True)

        if submitted and description:
            with st.spinner("Analyzing meal with AI..."):
                meal_data = {
                    "description": description,
                    "meal_type": None if meal_type == "Auto-detect" else meal_type.lower(),
                    "logged_at": datetime.combine(log_date, datetime.now().time()).isoformat(),
                    "notes": notes if notes else None
                }
                result = api_request("POST", "/meals", meal_data)

                if result:
                    st.success("Meal logged successfully!")

                    # Display results in colored cards
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.markdown(render_stat_card(result.get("calories", "?"), "Calories", "calories-value"), unsafe_allow_html=True)
                    with col2:
                        st.markdown(render_stat_card(f"{result.get('protein', '?')}g", "Protein", "protein-value"), unsafe_allow_html=True)
                    with col3:
                        st.markdown(render_stat_card(f"{result.get('carbs', '?')}g", "Carbs", "carbs-value"), unsafe_allow_html=True)
                    with col4:
                        st.markdown(render_stat_card(f"{result.get('fat', '?')}g", "Fat", "fat-value"), unsafe_allow_html=True)

# Log Workout page
elif page == "Log Workout":
    st.markdown("""
    <div class="main-header">
        <h1>Log a Workout</h1>
        <p>Tell us what you did and we'll track it</p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("workout_form"):
        description = st.text_area(
            "What did you do?",
            placeholder="e.g., 30 minutes on treadmill, then 3 sets of bicep curls and shoulder press",
            height=100
        )

        col1, col2 = st.columns(2)
        with col1:
            workout_type = st.selectbox(
                "Workout type (optional)",
                ["Auto-detect", "Strength", "Cardio", "Flexibility", "Mixed"]
            )
        with col2:
            log_date = st.date_input("Date", value=date.today())

        col3, col4 = st.columns(2)
        with col3:
            duration = st.number_input("Duration (minutes, optional)", min_value=0, value=0)
        with col4:
            notes = st.text_input("Notes (optional)")

        submitted = st.form_submit_button("Log Workout", type="primary", use_container_width=True)

        if submitted and description:
            with st.spinner("Analyzing workout with AI..."):
                workout_data = {
                    "description": description,
                    "workout_type": None if workout_type == "Auto-detect" else workout_type.lower(),
                    "duration_minutes": duration if duration > 0 else None,
                    "logged_at": datetime.combine(log_date, datetime.now().time()).isoformat(),
                    "notes": notes if notes else None
                }
                result = api_request("POST", "/workouts", workout_data)

                if result:
                    st.success("Workout logged successfully!")

                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.markdown(render_stat_card(result.get("workout_type", "?").title(), "Type", ""), unsafe_allow_html=True)
                    with col2:
                        st.markdown(render_stat_card(f"{result.get('duration_minutes', '?')} min", "Duration", ""), unsafe_allow_html=True)
                    with col3:
                        st.markdown(render_stat_card(result.get("calories_burned", "?"), "Burned", "calories-value"), unsafe_allow_html=True)

# Profile page - Age, Weight, and Body Measurements
elif page == "Profile":
    st.markdown("""
    <div class="main-header">
        <h1>Profile</h1>
        <p>Track your body measurements and progress</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["My Profile", "Log Weight", "Weight History"])

    with tab1:
        st.markdown("### Personal Information")

        # Fetch current profile
        profile = api_request("GET", "/profile/")

        if profile:
            with st.form("profile_form"):
                col1, col2 = st.columns(2)

                with col1:
                    name = st.text_input("Name", value=profile.get("name") or "")
                    age = st.number_input("Age", min_value=0, max_value=120,
                                         value=profile.get("age") or 0)
                    height = st.number_input("Height (cm)", min_value=0.0, max_value=300.0,
                                            value=float(profile.get("height") or 0))

                with col2:
                    target_weight = st.number_input("Target Weight (lbs)", min_value=0.0, max_value=500.0,
                                                   value=float(profile.get("target_weight") or 0))
                    activity_level = st.selectbox(
                        "Activity Level",
                        ["sedentary", "light", "moderate", "active", "very_active"],
                        index=["sedentary", "light", "moderate", "active", "very_active"].index(
                            profile.get("activity_level") or "moderate"
                        )
                    )

                submitted = st.form_submit_button("Save Profile", type="primary", use_container_width=True)

                if submitted:
                    profile_data = {
                        "name": name if name else None,
                        "age": age if age > 0 else None,
                        "height": height if height > 0 else None,
                        "target_weight": target_weight if target_weight > 0 else None,
                        "activity_level": activity_level
                    }
                    result = requests.put(f"{API_BASE_URL}/profile/", json=profile_data)
                    if result.status_code == 200:
                        st.success("Profile updated!")
                        st.rerun()
                    else:
                        st.error("Failed to update profile")

    with tab2:
        st.markdown("### Log Today's Weight")

        with st.form("weight_form"):
            col1, col2 = st.columns(2)

            with col1:
                weight = st.number_input("Weight (lbs)", min_value=0.0, max_value=500.0, step=0.1)
            with col2:
                body_fat = st.number_input("Body Fat % (optional)", min_value=0.0, max_value=100.0, step=0.1)

            measure_date = st.date_input("Date", value=date.today())
            notes = st.text_input("Notes (optional)", placeholder="e.g., After morning workout")

            submitted = st.form_submit_button("Log Weight", type="primary", use_container_width=True)

            if submitted and weight > 0:
                measurement_data = {
                    "weight": weight,
                    "body_fat_percentage": body_fat if body_fat > 0 else None,
                    "notes": notes if notes else None,
                    "measured_at": datetime.combine(measure_date, datetime.now().time()).isoformat()
                }
                result = api_request("POST", "/profile/measurements/", measurement_data)
                if result:
                    st.success("Weight logged!")

                    # Show current stats
                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown(render_stat_card(f"{weight} lbs", "Current Weight", ""), unsafe_allow_html=True)
                    with col2:
                        if body_fat > 0:
                            st.markdown(render_stat_card(f"{body_fat}%", "Body Fat", ""), unsafe_allow_html=True)

    with tab3:
        st.markdown("### Weight History")

        days = st.slider("Show measurements from last N days", 7, 365, 90, key="weight_history_days")
        measurements = api_request("GET", "/profile/measurements/", {"days": days})

        if measurements:
            # Weight chart
            import pandas as pd

            df = pd.DataFrame(measurements)
            df['measured_at'] = pd.to_datetime(df['measured_at'])
            df = df.sort_values('measured_at')

            if not df.empty and 'weight' in df.columns:
                st.line_chart(df.set_index('measured_at')['weight'])

            # Stats
            if len(measurements) > 1:
                latest = measurements[0]['weight']
                oldest = measurements[-1]['weight']
                change = latest - oldest if latest and oldest else 0

                col1, col2, col3 = st.columns(3)
                with col1:
                    st.markdown(render_stat_card(f"{latest} lbs" if latest else "N/A", "Current", ""), unsafe_allow_html=True)
                with col2:
                    st.markdown(render_stat_card(f"{oldest} lbs" if oldest else "N/A", "Starting", ""), unsafe_allow_html=True)
                with col3:
                    change_str = f"{change:+.1f} lbs" if change else "N/A"
                    st.markdown(render_stat_card(change_str, "Change", "protein-value" if change < 0 else "calories-value"), unsafe_allow_html=True)

            st.markdown("---")

            # List view
            for m in measurements[:20]:
                with st.expander(f"{m.get('weight', 'N/A')} lbs - {m['measured_at'][:10]}"):
                    col1, col2 = st.columns(2)
                    col1.metric("Weight", f"{m.get('weight', 'N/A')} lbs")
                    col2.metric("Body Fat", f"{m.get('body_fat_percentage', 'N/A')}%")

                    if m.get('notes'):
                        st.caption(f"Notes: {m['notes']}")

                    if st.button("Delete", key=f"del_measurement_{m['id']}", type="secondary"):
                        if api_request("DELETE", f"/profile/measurements/{m['id']}"):
                            st.success("Deleted!")
                            st.rerun()
        else:
            st.info("No weight measurements logged yet. Start tracking to see your progress!")

# History page
elif page == "History":
    st.markdown("""
    <div class="main-header">
        <h1>History</h1>
        <p>Review your fitness journey</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["Meals", "Workouts"])

    with tab1:
        days = st.slider("Show meals from last N days", 1, 30, 7)
        meals = api_request("GET", "/meals", {"days": days})

        if meals:
            for meal in meals:
                with st.expander(f"{meal['description'][:60]}{'...' if len(meal['description']) > 60 else ''} ({meal['logged_at'][:10]})"):
                    col1, col2, col3, col4 = st.columns(4)
                    col1.metric("Calories", meal.get("calories", "N/A"))
                    col2.metric("Protein", f"{meal.get('protein', 'N/A')}g")
                    col3.metric("Carbs", f"{meal.get('carbs', 'N/A')}g")
                    col4.metric("Fat", f"{meal.get('fat', 'N/A')}g")

                    if st.button("Delete", key=f"del_meal_{meal['id']}", type="secondary"):
                        if api_request("DELETE", f"/meals/{meal['id']}"):
                            st.success("Deleted!")
                            st.rerun()
        else:
            st.info("No meals logged yet.")

    with tab2:
        days = st.slider("Show workouts from last N days", 1, 30, 7, key="workout_days")
        workouts = api_request("GET", "/workouts", {"days": days})

        if workouts:
            for workout in workouts:
                with st.expander(f"{workout['description'][:60]}{'...' if len(workout['description']) > 60 else ''} ({workout['logged_at'][:10]})"):
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Type", workout.get("workout_type", "N/A"))
                    col2.metric("Duration", f"{workout.get('duration_minutes', 'N/A')} min")
                    col3.metric("Burned", f"{workout.get('calories_burned', 'N/A')} cal")

                    if st.button("Delete", key=f"del_workout_{workout['id']}", type="secondary"):
                        if api_request("DELETE", f"/workouts/{workout['id']}"):
                            st.success("Deleted!")
                            st.rerun()
        else:
            st.info("No workouts logged yet.")

# AI Insights page
elif page == "AI Insights":
    st.markdown("""
    <div class="main-header">
        <h1>AI Insights</h1>
        <p>Get personalized analysis and recommendations</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["Weekly Summary", "Ask a Question"])

    with tab1:
        if st.button("Generate Weekly Summary", type="primary", use_container_width=True):
            with st.spinner("Analyzing your week..."):
                result = api_request("GET", "/insights/weekly-summary")
                if result:
                    st.markdown(result["summary"])
                    st.caption(f"Based on {result['data_counts']['meals']} meals and {result['data_counts']['workouts']} workouts")

    with tab2:
        st.write("Ask anything about your fitness data:")

        question = st.text_input(
            "Your question",
            placeholder="e.g., Am I getting enough protein? How consistent have I been with workouts?"
        )

        days_to_analyze = st.slider("Days of data to analyze", 7, 90, 30)

        if st.button("Ask", type="primary", use_container_width=True) and question:
            with st.spinner("Thinking..."):
                result = api_request("POST", "/insights/analyze", {
                    "question": question,
                    "days": days_to_analyze
                })
                if result:
                    st.markdown(result["insight"])

# Settings page - Icon Selection
elif page == "Settings":
    st.markdown("""
    <div class="main-header">
        <h1>Settings</h1>
        <p>Customize your FitTrack experience</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Choose Your App Icon")
    st.write("Select from these minimalist fitness-themed icons:")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="icon-preview">
            <h4>Option 1: Dumbbell</h4>
            <p>Coral/Orange gradient</p>
        </div>
        """, unsafe_allow_html=True)
        # Display SVG icon
        svg_path = APP_DIR / "assets" / "icon1_dumbbell.svg"
        if svg_path.exists():
            st.image(str(svg_path), width=100)
        st.caption("Classic strength training icon")

    with col2:
        st.markdown("""
        <div class="icon-preview">
            <h4>Option 2: Flexed Arm</h4>
            <p>Teal/Cyan gradient</p>
        </div>
        """, unsafe_allow_html=True)
        svg_path = APP_DIR / "assets" / "icon2_flexed_arm.svg"
        if svg_path.exists():
            st.image(str(svg_path), width=100)
        st.caption("Show your strength!")

    with col3:
        st.markdown("""
        <div class="icon-preview">
            <h4>Option 3: Power Bolt</h4>
            <p>Electric blue/purple</p>
        </div>
        """, unsafe_allow_html=True)
        svg_path = APP_DIR / "assets" / "icon3_lightning_muscle.svg"
        if svg_path.exists():
            st.image(str(svg_path), width=100)
        st.caption("Energy and power")

    st.markdown("---")
    st.markdown("### Theme Colors")
    st.write("Current theme uses an **electric blue-purple** palette with teal accents.")

    # Color preview
    st.markdown(f"""
    <div style="display: flex; gap: 10px; margin-top: 1rem;">
        <div style="width: 60px; height: 60px; background: {THEME['primary']}; border-radius: 8px;" title="Primary"></div>
        <div style="width: 60px; height: 60px; background: {THEME['secondary']}; border-radius: 8px;" title="Secondary"></div>
        <div style="width: 60px; height: 60px; background: {THEME['accent']}; border-radius: 8px;" title="Accent"></div>
        <div style="width: 60px; height: 60px; background: {THEME['calories']}; border-radius: 8px;" title="Calories"></div>
        <div style="width: 60px; height: 60px; background: {THEME['protein']}; border-radius: 8px;" title="Protein"></div>
        <div style="width: 60px; height: 60px; background: {THEME['carbs']}; border-radius: 8px;" title="Carbs"></div>
        <div style="width: 60px; height: 60px; background: {THEME['fat']}; border-radius: 8px;" title="Fat"></div>
    </div>
    <p style="color: #666; margin-top: 0.5rem; font-size: 0.85rem;">Primary | Secondary | Accent | Calories | Protein | Carbs | Fat</p>
    """, unsafe_allow_html=True)
