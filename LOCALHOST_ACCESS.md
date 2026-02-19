# 🌐 LOCALHOST ACCESS GUIDE

## ✅ SYSTEM IS NOW RUNNING!

---

## 🔗 Access URLs

### Dashboard (Web Interface)
```
File: index.html (already opened in browser)
Or visit: file:///[your-path]/index.html
```

### Backend API
```
http://localhost:5000/api
```

### Test Endpoints
```
http://localhost:5000/api/departments
http://localhost:5000/api/students
```

---

## 🔑 Login Credentials

```
Admin Account:
  Username: admin
  Password: admin123

Faculty Account:
  Username: faculty1
  Password: faculty123
```

---

## 🚀 Quick Start Commands

### Start Everything (One Click)
```
Double-click: START_SYSTEM.bat
```

### Start Backend Only
```
Double-click: START_BACKEND.bat
```

### Open Dashboard Only
```
Double-click: index.html
```

---

## 📊 What's Running

```
✅ Backend Server
   Port: 5000
   URL: http://localhost:5000
   Status: Running in command window

✅ Dashboard
   File: index.html
   Status: Opened in browser
   
✅ Database
   Type: SQLite
   File: backend/academic_intelligence.db
   Students: 100 loaded
```

---

## 🧪 Test the System

### Test 1: Backend is Running
Open in browser: http://localhost:5000/api/departments

**Expected**: JSON response with department data

### Test 2: Login Works
1. Dashboard should be open in browser
2. Enter: admin / admin123
3. Click Login

**Expected**: Dashboard with risk summary

### Test 3: View Student
1. Scroll to student list
2. Click "View Analytics" on any student

**Expected**: Detailed analytics page

---

## 🔧 Troubleshooting

### Dashboard shows "Cannot connect to server"
**Solution**: 
1. Check if backend window is open
2. Look for "Running on http://127.0.0.1:5000"
3. If not, run START_BACKEND.bat

### Port 5000 already in use
**Solution**:
```bash
netstat -ano | findstr :5000
taskkill /PID <process_id> /F
```

### Need to restart
**Solution**:
1. Close backend command window
2. Run START_SYSTEM.bat again

---

## 📱 Browser Compatibility

✅ Chrome (Recommended)
✅ Edge
✅ Firefox
✅ Safari

---

## 🎯 Next Steps

1. ✅ Backend is running on localhost:5000
2. ✅ Dashboard is open in browser
3. ✅ Login with admin/admin123
4. ✅ Explore the system!

---

## 💡 Tips

- Keep the backend command window open
- Don't close it while using the system
- You can minimize it to taskbar
- Dashboard will work as long as backend is running

---

## 🛑 To Stop the System

1. Close the backend command window
2. Or press Ctrl+C in the backend window

---

**System Status: ✅ RUNNING ON LOCALHOST**

**Access Now:**
- Dashboard: Already open in browser
- Backend: http://localhost:5000
- Login: admin / admin123

**Enjoy exploring the Academic Intelligence System! 🎓**
