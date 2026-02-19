# Smart Academic Performance Intelligence System

## System Overview
A comprehensive analytics platform for tracking and analyzing student performance with automated risk detection and intervention recommendations.

## Architecture

### System Components
```
┌─────────────────┐      ┌──────────────────┐      ┌─────────────────┐
│  React Frontend │ ───> │  Flask REST API  │ ───> │   PostgreSQL    │
│   (Dashboard)   │ <─── │   (Business      │ <─── │   (Database)    │
└─────────────────┘      │    Logic)        │      └─────────────────┘
                         └──────────────────┘
                                  │
                         ┌────────▼─────────┐
                         │ Analytics Engine │
                         │ (Pandas/NumPy)   │
                         └──────────────────┘
```

### Technology Stack
- **Backend**: Flask (Python 3.9+)
- **Database**: PostgreSQL 14+
- **Analytics**: Pandas, NumPy, Scikit-learn
- **Frontend**: React 18, Recharts, Axios
- **Authentication**: JWT

## Database Schema

### Core Tables
1. **users** - Admin and Faculty accounts
2. **departments** - Academic departments
3. **subjects** - Course subjects
4. **students** - Student records
5. **assessments** - Assessment definitions
6. **marks** - Student marks entries
7. **interventions** - Faculty interventions
8. **risk_alerts** - Automated alerts

## Features

### Role-Based Access
- **Admin**: Manage departments, subjects, thresholds, view all analytics
- **Faculty**: Enter marks, view assigned subjects, record interventions

### Performance Classification
- **Critical Risk**: Avg < 40% or declining trend > 15%
- **Moderate Risk**: Avg 40-50% or declining trend 10-15%
- **Stable**: Avg > 50% and stable/improving trend

### Analytics Capabilities
1. **Average Score Calculation**: Weighted by assessment type
2. **Trend Analysis**: Linear regression across assessments
3. **Subject Difficulty Normalization**: Z-score normalization
4. **Performance Variance Detection**: Standard deviation analysis
5. **Explainable Insights**: Natural language explanations

### Dashboard Features
- Risk heatmap visualization
- Subject-wise pass rate comparison
- Student progress tracking
- Intervention effectiveness metrics

## Installation

### Prerequisites
```bash
Python 3.9+
Node.js 16+
PostgreSQL 14+
```

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Database Setup
```bash
# Create database
createdb academic_intelligence

# Run migrations
python manage.py init_db
```

### Frontend Setup
```bash
cd frontend
npm install
```

## Configuration

### Environment Variables (.env)
```
DATABASE_URL=postgresql://user:password@localhost/academic_intelligence
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
FLASK_ENV=development
```

## Running the Application

### Backend
```bash
cd backend
python app.py
# Runs on http://localhost:5000
```

### Frontend
```bash
cd frontend
npm start
# Runs on http://localhost:3000
```

## API Documentation

### Authentication
- POST `/api/auth/login` - User login
- POST `/api/auth/logout` - User logout

### Students
- GET `/api/students` - List all students
- POST `/api/students` - Create student
- GET `/api/students/<id>` - Get student details
- GET `/api/students/<id>/analytics` - Get student analytics

### Marks
- POST `/api/marks` - Enter marks
- GET `/api/marks/subject/<id>` - Get marks by subject
- PUT `/api/marks/<id>` - Update marks

### Analytics
- GET `/api/analytics/risk-summary` - Risk distribution
- GET `/api/analytics/subject-performance` - Subject-wise stats
- GET `/api/analytics/trends` - Performance trends
- POST `/api/analytics/predict-risk` - ML-based prediction

### Interventions
- POST `/api/interventions` - Record intervention
- GET `/api/interventions/student/<id>` - Get student interventions
- GET `/api/interventions/effectiveness` - Intervention metrics

### Reports
- GET `/api/reports/export/pdf` - Export PDF report
- GET `/api/reports/export/excel` - Export Excel report

## Analytics Algorithms

### Risk Score Calculation
```
risk_score = (
    0.4 * (1 - normalized_average) +
    0.3 * trend_penalty +
    0.2 * variance_penalty +
    0.1 * attendance_penalty
)
```

### Trend Analysis
Uses linear regression to detect performance trajectory:
- Positive slope: Improving
- Negative slope: Declining
- Flat: Stable

### Subject Difficulty Normalization
Z-score normalization: `z = (x - μ) / σ`

## Sample Data

Sample dataset included in `backend/sample_data.py`
- 100 students
- 5 subjects
- 3 assessments per subject
- Various performance patterns

## Deployment

### Production Setup
```bash
# Use Gunicorn for Flask
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Build React for production
cd frontend
npm run build

# Serve with Nginx
```

### Docker Deployment
```bash
docker-compose up -d
```

## Security Features
- JWT-based authentication
- Password hashing (bcrypt)
- Role-based authorization
- SQL injection prevention (SQLAlchemy ORM)
- CORS configuration

## Testing
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## License
MIT License
