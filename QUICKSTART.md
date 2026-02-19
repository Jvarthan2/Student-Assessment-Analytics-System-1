# Quick Start Guide

Get the Smart Academic Performance Intelligence System running in 5 minutes!

## Prerequisites Check

```bash
# Check Python version (need 3.9+)
python --version

# Check Node.js version (need 16+)
node --version

# Check PostgreSQL (need 14+)
psql --version
```

If any are missing, install them first.

---

## Option 1: Docker (Easiest - 2 minutes)

### Step 1: Install Docker
- **Windows/Mac**: Download Docker Desktop from https://www.docker.com/products/docker-desktop
- **Linux**: `sudo apt install docker.io docker-compose`

### Step 2: Start Everything
```bash
# Navigate to project directory
cd academic-intelligence-system

# Start all services (database, backend, frontend)
docker-compose up -d

# Wait 30 seconds for services to initialize

# Load sample data
docker-compose exec backend python sample_data.py
```

### Step 3: Access Application
- Open browser: http://localhost:3000
- Login with: `admin` / `admin123`

**Done! 🎉**

---

## Option 2: Manual Setup (10 minutes)

### Step 1: Setup Database
```bash
# Start PostgreSQL service
# Windows: Start from Services
# Mac: brew services start postgresql
# Linux: sudo systemctl start postgresql

# Create database
psql -U postgres
CREATE DATABASE academic_intelligence;
CREATE USER acaduser WITH PASSWORD 'password123';
GRANT ALL PRIVILEGES ON DATABASE academic_intelligence TO acaduser;
\q
```

### Step 2: Setup Backend
```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
echo "DATABASE_URL=postgresql://acaduser:password123@localhost:5432/academic_intelligence" > .env
echo "SECRET_KEY=dev-secret-key" >> .env
echo "JWT_SECRET_KEY=jwt-secret-key" >> .env

# Load sample data
python sample_data.py

# Start backend server
python app.py
```

Backend will run on http://localhost:5000

### Step 3: Setup Frontend (New Terminal)
```bash
cd frontend

# Install dependencies
npm install

# Create environment file
echo "REACT_APP_API_URL=http://localhost:5000/api" > .env

# Start frontend
npm start
```

Frontend will open automatically at http://localhost:3000

### Step 4: Login
- Username: `admin`
- Password: `admin123`

**Done! 🎉**

---

## First Steps After Login

### 1. Explore Dashboard
- View risk summary (Critical/Moderate/Stable students)
- Check subject performance charts
- Click on risk heatmap to see student details

### 2. View Student List
- Click "Students" in navigation
- Search for specific students
- Click "View Analytics" for detailed insights

### 3. View Student Analytics
- See overall performance and risk level
- Read explainable insights
- View subject-wise performance graphs
- Check trend analysis

### 4. Record Intervention (Faculty)
- Go to student detail page
- Click "Record Intervention"
- Fill in intervention details
- Track effectiveness over time

---

## Sample Data Overview

The system comes pre-loaded with:
- **100 students** with varied performance patterns
- **5 subjects**: Data Structures, Database Systems, Operating Systems, Computer Networks, Software Engineering
- **5 assessments per subject**: Quizzes, Assignments, Midterms
- **2 users**:
  - Admin: `admin` / `admin123`
  - Faculty: `faculty1` / `faculty123`

---

## Common Issues & Solutions

### Issue: "Connection refused" error
**Solution**: Make sure PostgreSQL is running
```bash
# Check status
# Windows: Check Services
# Mac: brew services list
# Linux: sudo systemctl status postgresql

# Start if not running
# Mac: brew services start postgresql
# Linux: sudo systemctl start postgresql
```

### Issue: "Module not found" in backend
**Solution**: Activate virtual environment and reinstall
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Issue: Frontend shows blank page
**Solution**: Check if backend is running
```bash
# Test backend
curl http://localhost:5000/api/departments

# If no response, restart backend
cd backend
python app.py
```

### Issue: "CORS error" in browser console
**Solution**: Verify REACT_APP_API_URL in frontend/.env
```bash
# Should be:
REACT_APP_API_URL=http://localhost:5000/api
```

---

## Testing the System

### Test 1: View Risk Summary
1. Login as admin
2. Dashboard should show risk distribution
3. Numbers should add up to 100 students

### Test 2: View Student Analytics
1. Go to Students page
2. Click "View Analytics" for any student
3. Should see:
   - Overall average and risk level
   - Insights with reasons and recommendations
   - Subject-wise performance
   - Performance graphs

### Test 3: Record Intervention
1. Login as faculty1
2. Go to any student detail page
3. Click "Record Intervention"
4. Fill form and submit
5. Should appear in interventions list

---

## API Testing (Optional)

### Test Authentication
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

Should return JWT token.

### Test Student List
```bash
# Replace <TOKEN> with token from login
curl http://localhost:5000/api/students \
  -H "Authorization: Bearer <TOKEN>"
```

Should return list of students.

---

## Next Steps

1. **Explore Analytics**
   - Check different student profiles
   - Compare subject performance
   - Analyze trends

2. **Customize Thresholds**
   - Modify risk thresholds in database
   - Adjust to your institution's standards

3. **Add Real Data**
   - Create your departments
   - Add your subjects
   - Import student records
   - Enter actual marks

4. **Deploy to Production**
   - Follow `docs/DEPLOYMENT.md`
   - Set up on server
   - Configure SSL
   - Set up backups

---

## Useful Commands

### Docker
```bash
# View logs
docker-compose logs -f

# Restart services
docker-compose restart

# Stop everything
docker-compose down

# Rebuild after code changes
docker-compose up -d --build
```

### Backend
```bash
# Activate environment
source venv/bin/activate  # Windows: venv\Scripts\activate

# Run backend
python app.py

# Reset database
python sample_data.py

# Check database
psql -U acaduser -d academic_intelligence
```

### Frontend
```bash
# Start development server
npm start

# Build for production
npm run build

# Run tests
npm test
```

---

## Getting Help

### Documentation
- **Architecture**: `docs/ARCHITECTURE.md`
- **Database**: `docs/DATABASE_SCHEMA.md`
- **Analytics**: `docs/ANALYTICS_ALGORITHMS.md`
- **Deployment**: `docs/DEPLOYMENT.md`
- **Full Summary**: `PROJECT_SUMMARY.md`

### Check Logs
```bash
# Backend logs (if running manually)
# Check terminal where python app.py is running

# Docker logs
docker-compose logs backend
docker-compose logs frontend

# Database logs
docker-compose logs db
```

---

## Performance Tips

1. **For 1000+ students**: Use Docker deployment
2. **For production**: Follow deployment guide
3. **For better performance**: 
   - Add database indexes
   - Enable query caching
   - Use connection pooling

---

## Security Reminders

Before deploying to production:
- [ ] Change default passwords
- [ ] Generate strong SECRET_KEY and JWT_SECRET_KEY
- [ ] Enable HTTPS
- [ ] Configure firewall
- [ ] Set up regular backups
- [ ] Update CORS settings

---

## Success Checklist

- [ ] Backend running on port 5000
- [ ] Frontend running on port 3000
- [ ] Can login with admin/admin123
- [ ] Dashboard shows risk summary
- [ ] Can view student list
- [ ] Can view student analytics
- [ ] Can see performance graphs
- [ ] Can record interventions

**All checked? You're ready to go! 🚀**

---

## Quick Reference

| Component | URL | Credentials |
|-----------|-----|-------------|
| Frontend | http://localhost:3000 | admin / admin123 |
| Backend API | http://localhost:5000/api | - |
| Database | localhost:5432 | acaduser / password123 |

---

**Need more help?** Check the full documentation in the `docs/` folder.

**Ready to customize?** Start by modifying the sample data or adding your own departments and subjects.

**Ready to deploy?** Follow the production deployment guide in `docs/DEPLOYMENT.md`.
