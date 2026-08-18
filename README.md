# Job Scout

An AI-powered job search platform that automatically searches and summarizes job listings from multiple sources using large language models.

## Overview

Job Scout is a Django-based web application that leverages AI agents to perform intelligent job searches across LinkedIn and Glassdoor. The system uses LangChain to orchestrate searches, Celery for async task processing, and Redis as a message broker. Users can submit job search prompts, and the AI agent autonomously searches job boards, processes data, and delivers curated job listings.

### Key Features

- **AI-Powered Search**: Use natural language prompts to find jobs matching your criteria
- **Multi-Source Scraping**: Searches LinkedIn and Glassdoor APIs simultaneously
- **Async Processing**: Celery workers handle time-consuming scraping tasks in the background
- **Job Summarization**: LLM-powered summaries of job descriptions, responsibilities, and requirements
- **User Accounts**: Save and manage your search history
- **Progress Tracking**: Real-time status updates on search progress

## Tech Stack

### Core Technologies
- **Backend**: Python 3.11+
- **Web Framework**: Django 5.2.8
- **Task Queue**: Celery 5.5.3 with Redis
- **AI/LLM**: LangChain with OpenAI GPT models
- **API Proxy**: BrightData Dataset API (LinkedIn & Glassdoor scraping)
- **Database**: SQLite (development), PostgreSQL (production-ready)

### Infrastructure
- **Containerization**: Docker & Docker Compose
- **Message Broker**: Redis
- **Reverse Proxy**: uv (package management)

## Project Structure

```
.
├── accounts/                    # User authentication & registration
│   ├── admin.py                # Admin interface configuration
│   ├── apps.py                 # AppConfig
│   ├── migrations/             # Database migrations
│   ├── models.py               # User models
│   ├── tests.py                # Authentication tests
│   ├── urls.py                 # URL routing for auth
│   ├── views.py                # View functions
│   └── templates/              # Login/Signup templates
│
├── core/                       # Django project settings
│   ├── asgi.py                 # ASGI config
│   ├── celery.py               # Celery configuration
│   ├── settings.py             # Project settings
│   ├── urls.py                 # Root URL configuration
│   └── wsgi.py                 # WSGI config
│
├── jobs/                      # Main job search application
│   ├── admin.py                # Admin panel for jobs
│   ├── apps.py                 # AppConfig
│   ├── llm_schemas.py          # Pydantic schemas for LLM output
│   ├── migrations/             # Database migrations
│   ├── models.py               # LLMResult, Snapshot, JobListingResult
│   ├── services.py             # BrightData API integration
│   ├── tasks.py                # Celery tasks
│   ├── tests.py                # Tests
│   ├── urls.py                 # Job search URLs
│   ├── views.py                # Views for job search UI
│   └── templates/              # Job search templates
│
├── job-saas/                  # Alternative Django configuration
│   └── (similar structure)
│
├── main.py                    # CLI demonstration script
├── manage.py                  # Django management commands
├── pyproject.toml            # Project dependencies (uv)
├── uv.lock                   # Locked dependencies
└── docker-compose.yml        # Docker container configuration
```

## Getting Started

### Prerequisites

- Python 3.11+
- Docker & Docker Compose (for production)
- BrightData API credentials
- OpenAI API key

### Local Development Setup

#### Method 1: Using `uv` (Recommended)

```bash
# Install uv if not already available
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
uv pip install -r pyproject.toml
```

#### Method 2: Using pip

```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies from pyproject.toml
pip install -e .
```

### Environment Setup

Create a `.env` file in the project root:

```env
# BrightData API Key (required for job scraping)
BRIGHTDATA_API_KEY=your_brightdata_api_key_here

# OpenAI API Key (required for LLM operations)
OPENAI_API_KEY=your_openai_api_key_here
```

### Database Setup

The project uses SQLite by default for development. For production, configure PostgreSQL in `core/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'jobsaas_db',
        'USER': 'jobsaas_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

Run migrations:

```bash
python manage.py migrate
```

### Running the Application

#### Development Mode

Run the development server with Celery worker:

```bash
# Terminal 1 - Start Django server
python manage.py runserver 0.0.0.0:8000

# Terminal 2 - Start Celery worker
celery -A core worker --loglevel=info
```

Access the application at:
- **Main Application**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin/

#### Using Docker Compose

```bash
# Build and start all services (Django, Redis, Celery)
docker-compose up --build -d

# Stop services
docker-compose down
```

## Usage

### 1. Create an Account

1. Navigate to `/accounts/signup/`
2. Fill in your credentials
3. Verify your email (if configured)

### 2. Start a Job Search

1. Navigate to `/search/`
2. Enter a natural language prompt such as:
   - "Senior Python developer in New York"
   - "Remote UX designer jobs at tech startups"
   - "Product manager positions in Berlin with $80k salary"

3. Click **Search** to kick off the job search

### 3. Monitor Progress

1. Go to `/results/` to view your saved searches
2. Check the status indicator:
   - **Pending**: Search initiated, not yet processing
   - **Processing**: Snapshots being gathered and scraped
   - **Ready**: AI processing complete

Wait typically 2-5 minutes for completion.

### 4. Review Results

When ready, you'll see:
- **Job Titles**: Company names and positions
- **Salary Ranges**: If available from source
- **Job Type**: Full-time, part-time, contract, etc.
- **Summary**: AI-generated job description summary
- **Requirements**: Skills, qualifications, experience level
- **Posted Date**: When the job was listed
- **Number of Applicants**: Competition indicator
- **View Job**: Direct link to the original posting

### Search Prompt Examples

| Goal | Example Prompt |
|------|----------------|
| Remote frontend role | "Remote frontend developer jobs focusing on React and Vue.js" |
| Senior engineering | "Senior Full Stack Engineer positions in London with Python backend" |
| Entry-level | "Junior data scientist roles in Europe with master's degree requirements" |
| Contract work | "3-month contract UX designer jobs in Berlin" |
| Specific salary | "Product manager jobs in New York paying between $120k-$180k" |

### API Reference

The Django admin panel provides access to all data models:

- **LLMResult**: Individual search queries (viewable in `/admin/`)
- **Snapshot**: Scraped data snapshots from BrightData API
- **JobListingResult**: AI-summarized job listings

```bash
# Access admin (requires superuser account)
python manage.py createsuperuser

# Visit admin at:
http://localhost:8000/admin/
```

## Configuration

### Celery Configuration

Located in `core/settings.py`:

```python
CELERY_BROKER_URL = 'redis://redis:6379/0'
CELERY_RESULT_BACKEND = 'redis://redis:6379/0'
CELERY_ACCEPT_CONTENT = ['json']
CELERY_RESULT_SERIALIZER = 'json'
CELERY_TIMEZONE = TIME_ZONE
```

### BrightData API Setup

Configure your BrightData credentials:

1. Sign up at BrightData (https://www.brightdata.com/)
2. Navigate to Dashboard → My Keys
3. Use your API key in `.env`
4. Use dataset IDs:
   - LinkedIn: `gd_lpfll7v5hcqtkxl6l`
   - Glassdoor: `gd_lpfbbndm1xnopbrcr0`

### OpenAI Configuration

Set environment variable:

```env
OPENAI_API_KEY=sk-your-openai-api-key
```

## Development

### Adding New Features

1. Follow Django best practices (DRY, separation of concerns)
2. Use the provided template structure:
   - Models (`models.py`)
   - Views (`views.py`)
   - Templates (`templates/`)
   - Tests (`tests.py`)

3. Add Celery tasks for async operations
4. Update admin configuration for debugging

### Testing

Run tests:

```bash
python manage.py test
python manage.py py.test
```

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Create a pull request

## Troubleshooting

### Celery not connecting to Redis

```bash
# Ensure Redis is running
docker-compose ps

# Check Redis health
curl http://localhost:6379
```

### LLM errors

```bash
# Check API key validity
echo $OPENAI_API_KEY

# Verify API access
curl https://api.openai.com/v1/models
curl -H "Authorization: Bearer $OPENAI_API_KEY" https://api.openai.com/v1/models
```

### Celery worker logs

```bash
tail -f celery-worker.log
```

## License

MIT License - See [LICENSE](LICENSE) file for details.

## Acknowledgments

- **BrightData**: For their powerful web scraping APIs
- **LangChain**: For AI agent orchestration
- **Celery**: For asynchronous task processing
- **OpenAI**: For GPT model integration

## Support

For issues, questions, or feature requests, please create an issue in the repository.

---

*Built with ❤️ using Django, Celery, and the power of AI*
