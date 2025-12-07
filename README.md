
# AI SaaS Starter

A production-ready template for building AI SaaS applications with Django, Vue 3, and Stripe.

## Features
- **Authentication**: JWT auth, Register, Login.
- **AI Integration**: OpenAI Chat (Streaming), DALL-E 3 Image Generation.
- **Billing**: Stripe Subscriptions (Free vs Pro).
- **Dashboard**: Modern Glassmorphism UI with TailwindCSS.
- **Docker**: Full dev environment.

## Quick Start

### Option 1: Docker (Recommended)
1. Copy `.env.example` to `.env` (optional, docker-compose uses example by default).
2. Run:
   ```bash
   docker-compose up --build
   ```
3. Visit `http://localhost:5173`.

### Option 2: Manual Setup

#### Backend
1. Navigate to `/backend`.
2. Install dependencies:
   ```bash
   uv pip install -r pyproject.toml --system
   # OR
   pip install django djangorestframework djangorestframework-simplejwt openai stripe django-cors-headers python-dotenv gunicorn uvicorn psycopg2-binary
   ```
3. Run migrations:
   ```bash
   python manage.py migrate
   ```
4. Start server:
   ```bash
   python manage.py runserver
   ```

#### Frontend
1. Navigate to `/frontend`.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start dev server:
   ```bash
   npm run dev
   ```

## Configuration
- Update `backend/core/settings.py` or `.env` with your OpenAI API Key and Stripe Keys.
- Stripe Webhook: Direct events to `http://localhost:8000/api/payments/webhook/`.
