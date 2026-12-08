
# AI Email Summarizer

## Project Description

AI Email Summarizer is a simple Python application that uses
the OpenAI ChatGPT API to summarize email content automatically.

It reads email content from a text file and generates a
structured summary containing the main topic, important points,
action items, and deadlines.

The project uses Python, OpenAI API, and python-dotenv.
It uses uv for fast dependency management and execution.

## Features

- Read email content from a text file.
- Generate AI-powered email summaries.
- Identify important information.
- Extract action items and deadlines.
- Display structured summaries in the terminal.
- Configure API credentials using environment variables.

## Technologies Used

- Python 3.10+
- OpenAI API
- python-dotenv
- uv

## Project Structure

email-summarizer/
    main.py
    email_reader.py
    summarizer.py
    .env
    .env.example
    pyproject.toml
    README.md

## Installation and Setup

### 1. Install uv

Windows:

    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

Linux / macOS:

    curl -LsSf https://astral.sh/uv/install.sh | sh

### 2. Clone or navigate to the project

    cd email-summarizer

### 3. Create virtual environment and install dependencies

    uv sync

### 4. Configure environment variables

Copy .env.example to .env.

Windows:

    copy .env.example .env

Linux / macOS:

    cp .env.example .env

Add your OpenAI API key to the .env file.

### 5. Create a sample email

Create a file named sample_email.txt and add some email content.

Example:

    Subject: Project Meeting

    Hi Team,

    We have scheduled a project meeting for Friday at 10 AM.

    Please prepare the development progress report and
    discuss the pending tasks.

    The updated report should be submitted by Thursday evening.

    Regards,
    Project Manager

### 6. Run the application

    uv run python main.py

You can also provide a custom email file:

    uv run python main.py --file my_email.txt

## Expected Output

    Processing email...

    ============================================================
    EMAIL SUMMARY
    ============================================================

    1. Subject / Main Topic
    Project Meeting Preparation

    2. Summary
    A project meeting is scheduled for Friday at 10 AM.

    3. Important Points
    - Prepare the development progress report.
    - Discuss pending tasks.

    4. Action Items
    - Complete the progress report.
    - Prepare pending task updates.

    5. Deadlines
    - Updated report: Thursday evening.

    ============================================================

## Future Improvements

- Integrate Gmail API to fetch emails automatically.
- Summarize multiple email conversations.
- Add FastAPI REST API endpoints.
- Store email summaries in a database.
- Export summaries to PDF.
- Build a web-based dashboard.
