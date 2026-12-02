# Demo 6 Capstone Hands-on Implementation Plan

## Project: NetPulse React Device Management (Hands-on 6)

**Status**: Starting implementation of incremental capstone
**Base Project**: Continuation of Hands-on 1-5 (capstone_5thproject)
**New Location**: /Users/dnaganna/Documents/vs/Capstone_HandsOn_Demo6/

---

## 📋 Requirements Summary

This is an **incremental build** that adds:
1. ✅ Verify existing backend (POST /devices, search, filters)
2. ✅ React Add Device form (Level 1)
3. ✅ React search and filter UI (Level 2)
4. ✅ Final verification and dashboard freeze

**NOT including:**
- ❌ Pagination UI
- ❌ Device status editing
- ❌ Authentication
- ❌ Docker or cloud deployment

---

## 🎯 Implementation Steps

### Step 1: Verify Existing Backend
**Status**: ⏳ TODO
**Goal**: Ensure POST /devices endpoint works correctly

Tasks:
- [ ] Run pytest (expect 16 passed)
- [ ] Start FastAPI server
- [ ] Test POST /devices in Swagger with valid data
- [ ] Verify GET /devices returns updated list
- [ ] Test duplicate device handling (expect 409)
- [ ] Verify CORS/Vite proxy for frontend access

### Step 2: Backend Verification - Device Registration
**Status**: ⏳ TODO  
**Goal**: Confirm backend is ready for React registration form

Tasks:
- [ ] Review POST /devices request schema
- [ ] Confirm required fields (name, device_type, ip_address, status)
- [ ] Verify validation rules
- [ ] Check error handling and status codes
- [ ] Run full test suite
- [ ] Generate test report

### Step 3: React Add Device Form
**Status**: ⏳ TODO
**Goal**: Build React component for device registration

Files to create/modify:
- [ ] `frontend/src/AddDeviceForm.tsx` - Form component
- [ ] `frontend/src/api.ts` - API integration
- [ ] Update `frontend/src/Dashboard.tsx` - Add button/modal

Features:
- [ ] Input fields for all required device fields
- [ ] Form validation
- [ ] Loading state during submission
- [ ] Success/error feedback
- [ ] Form reset after success
- [ ] Inventory refresh

### Step 4: Verify Backend Search & Filtering
**Status**: ⏳ TODO
**Goal**: Confirm GET /devices supports all required filters

Verify endpoints:
- [ ] GET /devices?search=Chennai → matching records
- [ ] GET /devices?status=offline → offline devices only
- [ ] GET /devices?device_type=router → routers only
- [ ] GET /devices?status=online&device_type=router → combined filters
- [ ] GET /devices?search=NoSuchDevice → empty list

### Step 5: React Search & Filter UI
**Status**: ⏳ TODO
**Goal**: Add search and filter controls to dashboard

Files to create/modify:
- [ ] `frontend/src/SearchFilters.tsx` - Filter component
- [ ] Update `frontend/src/Dashboard.tsx` - Integrate filters

Features:
- [ ] Search input (name/IP)
- [ ] Status filter (All/Online/Offline)
- [ ] Device Type filter (All/Router/Switch/Server)
- [ ] Clear Filters button
- [ ] Combined filter support
- [ ] Empty state messaging

### Step 6: Final Verification & Build
**Status**: ⏳ TODO
**Goal**: Verify complete application and freeze UI

Tasks:
- [ ] Run npm run build (expect success)
- [ ] Start npm run dev
- [ ] Test Add Device → registers → shows in table
- [ ] Test search functionality
- [ ] Test status filter
- [ ] Test device-type filter
- [ ] Test combined filters
- [ ] Verify summary cards accurate
- [ ] Screenshot final dashboard

---

## 📁 Project Structure

```
Capstone_HandsOn_Demo6/
├── app/
│   ├── main.py ...................... FastAPI app (unchanged from Demo 5)
│   ├── models.py .................... SQLAlchemy models
│   ├── database.py .................. Database config
│   ├── schemas.py ................... Pydantic schemas
│   └── repository.py ................ Data access layer
├── tests/
│   └── test_devices.py .............. 16 existing tests
├── scripts/
│   └── seed_devices.py .............. Seed script
├── frontend/
│   ├── src/
│   │   ├── main.tsx
│   │   ├── App.tsx .................. Main app
│   │   ├── Dashboard.tsx ............ Dashboard (enhanced for Demo 6)
│   │   ├── AddDeviceForm.tsx ........ NEW: Add device form
│   │   ├── SearchFilters.tsx ........ NEW: Search and filters
│   │   ├── api.ts ................... API service (enhanced)
│   │   └── types.ts ................. Types
│   ├── index.html
│   ├── vite.config.ts
│   ├── tsconfig.json
│   ├── package.json
│   └── dist/
├── requirements.txt
├── DEMO6_IMPLEMENTATION_PLAN.md .... THIS FILE
└── README.md

```

---

## 🔧 Key Technologies

**Backend** (unchanged):
- FastAPI 0.104.1
- SQLAlchemy 2.1.9
- Pydantic 2.14.4
- SQLite
- Pytest 7.4.3

**Frontend** (unchanged):
- React 18.3.1
- TypeScript 5.6.3
- Vite 5.4.21
- Fetch API

---

## 📊 Expected Results

### Backend Verification
```
pytest result: 16 passed (or similar)
Swagger: http://127.0.0.1:8000/docs
API: http://127.0.0.1:8000/devices
```

### React Dashboard (Final)
```
Dashboard at: http://localhost:5173/

Expected device count:
- Total: 17 (original 15 + 1 test + potential additions)
- Online: 13
- Offline: 4

UI Components:
✓ Statistics cards (total, online, offline)
✓ Add Device button/form
✓ Search input
✓ Status filter
✓ Device Type filter
✓ Clear Filters button
✓ Device inventory table
✓ Status badges
✓ Empty state handling
```

---

## ✅ Verification Checklist

### Backend (Step 1-2)
- [ ] pytest: 16 passed
- [ ] POST /devices: Creates device (201)
- [ ] Duplicate device: Returns 409
- [ ] GET /devices: Returns all devices
- [ ] GET /devices?search=X: Works
- [ ] GET /devices?status=online: Works
- [ ] GET /devices?device_type=router: Works
- [ ] Combined filters: Work together

### React Frontend (Step 3-5)
- [ ] Add Device form renders
- [ ] Form validates inputs
- [ ] Form submits to backend
- [ ] New device appears in table
- [ ] Search filters by name/IP
- [ ] Status filter works
- [ ] Device Type filter works
- [ ] Combined filters work
- [ ] Clear Filters works
- [ ] Summary cards update

### Build & Production (Step 6)
- [ ] npm run build: Succeeds
- [ ] npm run dev: Starts on 5173
- [ ] Dashboard loads without errors
- [ ] All features work
- [ ] Mobile responsive
- [ ] Final screenshot taken

---

## 📝 Notes

- Preserve all Hands-on 1-5 functionality
- Do NOT add pagination UI
- Do NOT edit device status after creation
- Do NOT add authentication
- Do NOT use Docker or cloud
- Keep existing database schema
- Maintain CORS/Vite proxy setup
- Keep test suite passing

---

## 🚀 Next Steps

1. Start Step 1: Verify existing backend
2. Run pytest and start FastAPI server
3. Test POST /devices in Swagger
4. Proceed to Step 2 when backend verified

---

**Last Updated**: December 2, 2026
**Project Location**: /Users/dnaganna/Documents/vs/Capstone_HandsOn_Demo6/
