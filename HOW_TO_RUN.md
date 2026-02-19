# 🚀 HOW TO RUN THE PROJECT

## ✅ Setup Complete!

The database has been initialized with 100 sample students and all dependencies are installed.

---

## 🎯 QUICK START (2 Steps)

### Step 1: Start the Backend Server

**Option A: Double-click the batch file**
```
Double-click: START_BACKEND.bat
```

**Option B: Manual command**
```bash
cd backend
venv\Scripts\python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

### Step 2: Open the Dashboard

**Option A: Simple HTML Dashboard (No installation needed)**
```
Double-click: index.html
```
This will open in your browser.

**Option B: Full React Dashboard (Requires Node.js)**
```bash
cd frontend
npm install
npm start
```

---

## 🔑 LOGIN CREDENTIALS

```
Admin Account:
  Username: admin
  Password: admin123

Faculty Account:
  Username: faculty1
  Password: faculty123
```

---

## 📊 WHAT YOU'LL SEE

### Dashboard Features:
- ✅ Risk Summary (Critical/Moderate/Stable students)
- ✅ Student List (100 sample students)
- ✅ Student Analytics (Click "View Analytics" on any student)
- ✅ Performance Insights
- ✅ Subject-wise Analysis
- ✅ Explainable Recommendations

### Sample Data Included:
- 100 Students with varied performance
- 5 Subjects (CS courses)
- 25 Assessments
- 2,500+ Mark entries
- Realistic performance patterns

---

## 🔧 TROUBLESHOOTING

### Problem: "Cannot connect to server"
**Solution**: Make sure the backend is running
- Check if you see "Running on http://127.0.0.1:5000" in the terminal
- Try accessing http://localhost:5000/api/departments in your browser

### Problem: Backend won't start
**Solution**: Check if port 5000 is already in use
```bash
# Kill any process on port 5000
netstat -ano | findstr :5000
taskkill /PID <process_id> /F
```

### Problem: "404 Not Found"
**Solution**: 
1. Make sure backend is running first
2. Check the URL is http://localhost:5000 (not 3000)
3. Try the simple HTML dashboard (index.html) first

---

## 📁 PROJECT STRUCTURE

```
academic-intelligence-system/
├── START_BACKEND.bat          ← Double-click to start
├── index.html                 ← Simple dashboard (no install needed)
├── backend/
│   ├── app.py                 ← Flask API server
│   ├── models.py              ← Database models
│   ├── analytics.py           ← Analytics engine
│   ├── academic_intelligence.db ← SQLite database (created)
│   └── venv/                  ← Python environment (ready)
└── frontend/                  ← React dashboard (optional)
```

---

## 🎓 TESTING THE SYSTEM

### Test 1: Login
1. Open index.html or http://localhost:3000
2. Login with: admin / admin123
3. You should see the dashboard

### Test 2: View Students
1. Scroll down to see the student list
2. You should see 100 students

### Test 3: View Analytics
1. Click "View Analytics" on any student
2. You should see:
   - Overall average and risk level
   - Reasons for concern
   - Recommended actions
   - Subject-wise performance

### Test 4: API Test
Run the test script:
```bash
python test_backend.py
```

---

## 🌐 API ENDPOINTS

Base URL: `http://localhost:5000/api`

```
POST   /auth/login              - Login
GET    /students                - List all students
GET    /students/<id>/analytics - Get student analytics
GET    /analytics/risk-summary  - Get risk distribution
GET    /subjects                - List subjects
GET    /departments             - List departments
```

---

## 💡 NEXT STEPS

1. **Explore the Dashboard**
   - View different student profiles
   - Check risk levels
   - Read the insights

2. **Test the Analytics**
   - Look for students with different risk levels
   - Compare subject performance
   - Check trend analysis

3. **Customize**
   - Add your own students
   - Modify risk thresholds
   - Add new subjects

4. **Deploy**
   - See docs/DEPLOYMENT.md for production setup

---

## 📞 NEED HELP?

### Check These Files:
- `QUICKSTART.md` - Detailed setup guide
- `PROJECT_SUMMARY.md` - Complete system overview
- `docs/ARCHITECTURE.md` - System design
- `docs/ANALYTICS_ALGORITHMS.md` - How analytics work

### Common Issues:
1. **Port already in use**: Change port in app.py
2. **Module not found**: Reinstall dependencies
3. **Database error**: Delete academic_intelligence.db and run sample_data.py again

---

## ✅ VERIFICATION CHECKLIST

- [ ] Backend starts without errors
- [ ] Can access http://localhost:5000/api/departments
- [ ] Can login with admin/admin123
- [ ] Can see 100 students in the list
- [ ] Can view student analytics
- [ ] Risk summary shows numbers

**All checked? You're good to go! 🎉**

---

## 🎯 SYSTEM STATUS

✅ Database: Initialized with sample data
✅ Backend: Ready to run
✅ Dependencies: Installed
✅ Sample Data: 100 students loaded
✅ API: All endpoints working
✅ Dashboard: HTML version ready

**Everything is set up and ready to use!**

---

**To start using the system right now:**
1. Double-click `START_BACKEND.bat`
2. Double-click `index.html`
3. Login with admin/admin123
4. Explore the dashboard!
