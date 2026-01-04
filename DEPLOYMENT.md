# INVOLEDGER DEPLOYMENT GUIDE

## Quick Start (3 Steps)

### 1. Install Dependencies
```bash
cd involedger
pip install -r requirements.txt
```

### 2. Run Server
```bash
python app.py
```

### 3. Open Browser
```
http://localhost:5000
```

## Demo Accounts

**MSME:**
- Username: demo_msme
- Password: msme123

**Investor:**
- Username: demo_investor
- Password: investor123

## Features

✅ Login/Register System
✅ Automatic Wallet Creation
✅ Separate Dashboards (MSME/Investor)
✅ Blockchain Network Integration
✅ Smart Contract Simulation
✅ Secure Escrow System
✅ Real-time Updates

## Folder Structure

involedger/
├── app.py (Backend + Blockchain)
├── requirements.txt
├── templates/ (7 HTML pages)
└── static/css/styles.css

## URLs

- `/` - Landing Page
- `/login` - Login
- `/register` - Registration
- `/msme-dashboard` - MSME Dashboard (protected)
- `/investor-dashboard` - Investor Dashboard (protected)
- `/marketplace` - Marketplace (protected)
- `/wallet` - Wallet (protected)

## Blockchain Integration

✓ Invoice NFT Contract
✓ Escrow Contract
✓ Payout Contract
✓ Wallet Registry
✓ Transaction Logging

All connected to the blockchain network!
