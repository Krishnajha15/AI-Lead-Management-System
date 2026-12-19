
# AI Lead Management & Follow-up System

An AI-powered CRM application designed to simplify lead management, prioritize sales opportunities, identify pending follow-ups, and generate personalized customer communication.

## Project Overview

The application helps sales teams manage customer records, track sales progress, identify high-priority opportunities, and generate personalized follow-up messages using Google's Gemini AI.

## Key Features

- Professional dashboard with real-time business metrics.
- Lead registration, search, filtering and deletion.
- Automatic rule-based lead priority scoring.
- Lead status and sales pipeline tracking.
- Automatic overdue and upcoming follow-up identification.
- AI-generated email and WhatsApp message drafts.
- Message editing and persistent message history.
- Interactive sales analytics using Plotly.
- Organized, user-friendly workspace navigation.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web interface |
| SQLite | Database |
| Pandas | Data processing |
| Plotly | Interactive visualizations |
| Google Gemini API | AI message generation |
| GitHub | Version control |

## Application Architecture

The application follows a modular architecture with separate components for the user interface, database management, business logic and AI integration.

    User
      |
    Streamlit Interface (app.py)
      |
      +-- Database Module (SQLite)
      +-- Lead Scoring Module
      +-- Follow-up Logic Module
      +-- Gemini AI Generator
      +-- Sales Analytics (Plotly)

## Project Structure

    AI-Lead-Management-System/
    ├── app.py
    ├── database.py
    ├── ai_generator.py
    ├── lead_scoring.py
    ├── followup_logic.py
    ├── requirements.txt
    ├── README.md
    ├── .gitignore
    └── .streamlit/
        └── config.toml

## Lead Scoring Methodology

| Qualification Factor | Maximum Score |
|---|---:|
| Purchase urgency | 30 |
| Budget confirmation | 25 |
| Customer interest | 25 |
| Decision-maker identification | 20 |
| Total | 100 |

Priority classification:

- High Priority: 70–100
- Medium Priority: 40–69
- Low Priority: 0–39

Lead scoring uses predefined business rules rather than machine-learning predictions.

## Installation and Setup

### Clone the repository

    git clone https://github.com/Krishnajha15/AI-Lead-Management-System.git
    cd AI-Lead-Management-System

### Create a virtual environment

    python -m venv venv
    venv\Scripts\activate

### Install dependencies

    pip install -r requirements.txt

### Configure Gemini API credentials

Create a .env file in the project root:

    GEMINI_API_KEY=your_api_key_here

Obtain an API key from:
https://aistudio.google.com/apikey

### Run the application

    python -m streamlit run app.py

Open http://localhost:8501 in your browser.

The SQLite database is initialized automatically.

## AI Integration Workflow

1. Select a customer from the database.
2. Choose a message format and communication tone.
3. Construct a personalized prompt using customer details.
4. Send the prompt to Gemini.
5. Review and edit the generated message.
6. Save the message to the customer's history.

The application generates communication drafts but does not automatically send them.

## Security and Limitations

- API credentials are excluded from version control.
- Database operations use parameterized SQL queries.
- The current version is a lightweight CRM prototype.
- SQLite cloud storage may reset after infrastructure restarts.
- The application does not yet support multi-user authentication.
- AI-generated messages require human review.
- Use synthetic customer data for public demonstrations.

## Future Enhancements

- Persistent PostgreSQL cloud database.
- User authentication and role-based access.
- Automated email and WhatsApp delivery.
- Intelligent follow-up scheduling and notifications.
- ML-based lead conversion prediction.
- Lead import and export functionality.
- Sales forecasting and revenue analytics.
- Detailed customer activity timelines.

## Author

Krishna Kumar Jha

B.Tech — Computer Science and Engineering (Data Science)

Gautam Buddha University
