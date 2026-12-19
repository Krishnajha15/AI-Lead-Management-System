<div align="center">

# AI Lead Management & Follow-up System

**A lightweight, AI-powered CRM for smarter lead prioritization, personalized communication, and sales pipeline visibility.**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Launch%20Application-16A34A?style=for-the-badge&logo=streamlit&logoColor=white)](https://ai-lead-crm-krishna.streamlit.app/)
[![GitHub Repository](https://img.shields.io/badge/GitHub-Source%20Code-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Krishnajha15/AI-Lead-Management-System)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Gemini AI](https://img.shields.io/badge/Gemini%20AI-4285F4?style=flat-square&logo=googlegemini&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white)

**[Explore the live application](https://ai-lead-crm-krishna.streamlit.app/)** · [Features](#key-features) · [Setup](#local-installation) · [Roadmap](#future-enhancements)

</div>

---

## Live Application

**Deployment:** [https://ai-lead-crm-krishna.streamlit.app/](https://ai-lead-crm-krishna.streamlit.app/)

The application is deployed on Streamlit Community Cloud. Use fictional lead information when trying the public demo. The demo may start with an empty database after a restart.

## Project Overview

Managing sales leads manually can result in missed follow-ups, inconsistent prioritization, and repetitive customer communication. This project brings those activities into a single CRM workspace.

The system combines structured lead management, rule-based lead scoring, date-based follow-up classification, generative AI for personalized messaging, and interactive analytics to support sales teams throughout the customer lifecycle.

## Key Features

| Feature | Description |
| --- | --- |
| Lead Management | Register, search, filter, update lead status, and delete customer records. |
| Lead Prioritization | Calculate a qualification score out of 100 and classify leads as High, Medium, or Low priority. |
| Follow-up Tracking | Identify overdue, due-today, upcoming, and initial-contact leads automatically. |
| AI Message Studio | Create personalized email and WhatsApp message drafts with Gemini, select a communication tone, edit the output, and save message history. |
| Sales Pipeline Analytics | Explore current sales stages, conversion rate, source distribution, priority distribution, and lead scores through interactive charts. |
| Overview Dashboard | Monitor key metrics, urgent follow-up tasks, and recent leads in one workspace. |

## Application Workflow

1. **Overview Dashboard** — Review key metrics and immediate action items.
2. **Add New Lead** — Capture customer details, qualification criteria, and follow-up date.
3. **All Leads** — Search records, filter by status or priority, and update sales stages.
4. **Lead Prioritization** — Rank active opportunities using qualification scores.
5. **Follow-up Center** — Identify customers who need attention.
6. **AI Message Studio** — Generate, review, edit, and save personalized drafts.
7. **Sales Analytics** — Evaluate lead distribution and sales performance.

## System Architecture

The application uses a modular Python architecture. The interface coordinates the database, business rules, and AI integration, keeping them separate from presentation logic.

```mermaid
flowchart TD
    U[Sales User] --> A[Streamlit CRM Interface]
    A --> B[Database Module]
    B <--> D[(SQLite Database)]
    A --> C[Lead Scoring]
    A --> E[Follow-up Classification]
    A --> F[AI Generator]
    F --> G[Gemini API]
    G --> F
    F --> A
    A --> H[Pandas and Plotly Analytics]
```

| Technology | Responsibility |
| --- | --- |
| Python | Core application and business logic |
| Streamlit | Interactive web interface and navigation |
| SQLite | Local lead and message-history storage |
| Pandas | Record processing and analytics |
| Plotly | Interactive charts and data visualization |
| Google Gemini API | Personalized follow-up text generation |
| Git and GitHub | Version control and source-code hosting |
| Streamlit Community Cloud | Online demo deployment |

## Lead Scoring Methodology

The system calculates a qualification score using four business factors.

| Factor | Maximum points |
| --- | ---: |
| Purchase urgency | 30 |
| Budget confirmation | 25 |
| Customer interest level | 25 |
| Decision-maker identification | 20 |
| **Total** | **100** |

| Score | Priority |
| --- | --- |
| 70–100 | 🔴 High |
| 40–69 | 🟠 Medium |
| 0–39 | 🟢 Low |

For example, a lead with medium urgency (15), a confirmed budget (25), medium interest (15), and no identified decision-maker (0) receives **55/100 — Medium Priority**.

These scores are rule-based qualification indicators, not statistically validated probabilities of conversion.

## Follow-up Classification

| Category | Classification rule |
| --- | --- |
| Overdue | Scheduled follow-up date is before today. |
| Due Today | Scheduled follow-up date is today. |
| Upcoming | Scheduled follow-up date is in the future. |
| Needs Initial Contact | No follow-up date or previous contact is recorded. |
| Not Scheduled | Previously contacted, with no next follow-up date. |
| Not Required | Lead is Converted or Lost. |

Closed leads are excluded from active follow-up requirements.

## AI Integration

The AI workflow retrieves selected lead context, constructs a prompt with the customer's name, company, interest, status, priority, and notes, and requests a message draft from Gemini.

Users can choose an email or WhatsApp format and a professional, friendly, persuasive, or formal tone. Generated text can be reviewed and edited before it is saved to message history.

**The system generates communication drafts; it does not send messages automatically.**

## Sales Analytics

The analytics dashboard includes:

- Total leads, converted leads, and conversion rate.
- Active pipeline and high-priority opportunities.
- Colour-coded pipeline and follow-up counts.
- Priority distribution and lead-source analysis.
- Lead-score distribution and detailed records.

Conversion rate is calculated as:

**Conversion rate (%) = (Converted leads / Total leads) × 100**

When no leads exist, the overview displays zero-valued metrics. Current stage counts represent a snapshot of the pipeline, not historical stage-to-stage conversion rates.

## Project Structure

```text
AI-Lead-Management-System/
├── app.py                 # Streamlit interface and analytics
├── database.py            # SQLite operations and message history
├── lead_scoring.py        # Qualification rules
├── followup_logic.py      # Follow-up classification
├── ai_generator.py        # Gemini AI integration
├── requirements.txt       # Python dependencies
├── .gitignore             # Excluded credentials and local files
├── .streamlit/
│   └── config.toml        # Application theme
└── README.md
```

## Local Installation

### 1. Clone the repository

```bash
git clone https://github.com/Krishnajha15/AI-Lead-Management-System.git
cd AI-Lead-Management-System
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Or on Windows Command Prompt:

```bat
venv\Scripts\activate.bat
```

On macOS or Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Obtain an API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create a `.env` file in the project root:

```dotenv
GEMINI_API_KEY=your_api_key_here
```

Keep this file private. On Streamlit Community Cloud, set the key in the app's Secrets settings rather than committing it to GitHub.

### 5. Start the application

```bash
python -m streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser. The application initializes its SQLite database automatically.

## Security and Current Limitations

- Credentials and local database files are excluded from version control.
- User-provided database values are passed through parameterized SQL queries.
- SQLite persists data on the local computer, but cloud instance restarts or replacements can reset demo records.
- The current application does not implement multi-user authentication or per-user data isolation.
- AI-generated drafts require human review; they may be inaccurate or unsuitable without editing.
- API availability and usage limits depend on the configured Gemini account.
- Use fictional customer information in the public demo and avoid entering confidential data.

## Future Enhancements

- [ ] Hosted PostgreSQL database for persistent cloud storage.
- [ ] Authentication and role-based access controls.
- [ ] Automated email and WhatsApp delivery with user approval.
- [ ] Scheduled follow-up reminders and notifications.
- [ ] Lead editing, bulk CSV import, and export.
- [ ] Dedicated activity timeline and explicit contact logging.
- [ ] AI-assisted lead qualification and predictive conversion scoring.
- [ ] Sales forecasting and advanced reporting.

## Author

**Krishna Kumar Jha**  
B.Tech — Computer Science & Engineering (Data Science)  
Gautam Buddha University

[GitHub Profile](https://github.com/Krishnajha15) · [Live Application](https://ai-lead-crm-krishna.streamlit.app/)

---

<div align="center">
Built with Python, Streamlit, SQLite, Plotly and Gemini AI.
</div>
