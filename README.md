# Involedger - Decentralized Invoice Financing Marketplace

A blockchain-based platform with authentication, separate dashboards, and secure wallet integration.

## 🚀 Features

### Authentication System
- ✅ User Registration (MSME / Investor)
- ✅ Secure Login with Session Management
- ✅ Automatic Wallet Creation on Registration
- ✅ Role-Based Access Control

### MSME Dashboard
- ✅ Mint Invoice NFTs on Blockchain
- ✅ Track All Minted Invoices
- ✅ View Funding Progress
- ✅ Blockchain Transaction History

### Investor Dashboard
- ✅ View Investment Portfolio
- ✅ Track Returns (8% ROI)
- ✅ Investment Statistics
- ✅ Active Escrow Contracts

### Marketplace
- ✅ Browse Available Invoice NFTs
- ✅ View Risk Scores
- ✅ Invest in Invoices
- ✅ Secure Escrow Locking

### Wallet Management
- ✅ View Wallet Balance
- ✅ Transaction History
- ✅ Blockchain Network Info
- ✅ Wallet Address Display

## 🔧 Installation

1. **Install Dependencies:**
```bash
cd involedger
pip install -r requirements.txt
```

2. **Run Server:**
```bash
python app.py
```

3. **Access Application:**
```
http://localhost:5000
```

## 👤 Demo Accounts

### MSME Account
- Username: `demo_msme`
- Password: `msme123`
- Access: Mint invoices, track NFTs

### Investor Account
- Username: `demo_investor`
- Password: `investor123`
- Access: Browse marketplace, invest

## 🔗 Blockchain Architecture

### Invoice NFT Contract (ERC-721)
```
- Unique token per invoice
- Stores: ID, amount, due date, risk score
- Owner: MSME wallet address
- Immutable metadata
```

### Escrow Smart Contract
```
- Locks investor funds
- Mapping: investor → invested NFT IDs
- Mapping: NFT ID → list of investors
- Release conditions coded
- No central authority access
```

### Payout Contract
```
- Automatic return calculation (8%)
- Distributes to all investors
- Triggered by payment confirmation
- Updates wallet balances
```

## 🔐 Security Features

1. **Session-Based Authentication**
   - Secure password hashing (SHA-256)
   - Server-side session management
   - Role-based access control

2. **Blockchain Security**
   - Funds locked cryptographically
   - Immutable transaction history
   - Smart contract enforcement

3. **Wallet Integration**
   - Automatic wallet creation
   - Blockchain wallet registry
   - Transaction signing simulation

## 📊 API Endpoints

### Authentication
- `POST /api/register` - Register user
- `POST /api/login` - Login user
- `POST /api/logout` - Logout user
- `GET /api/check-session` - Check login status

### MSME
- `POST /api/mint-invoice` - Mint invoice NFT
- `GET /api/my-invoices` - Get user's invoices

### Investor
- `GET /api/my-investments` - Get investments
- `POST /api/invest` - Make investment

### Marketplace
- `GET /api/marketplace` - Get all invoices
- `GET /api/invoice/<nft_id>` - Get invoice details

### Wallet
- `GET /api/wallet-info` - Get wallet info
- `GET /api/blockchain-stats` - Network statistics

## 🎯 Usage Flow

### For MSME:
1. Register → Select "MSME" type
2. Login → Auto-redirect to MSME Dashboard
3. Fill invoice details → Mint NFT
4. Track funding in real-time
5. View transactions in Wallet

### For Investors:
1. Register → Select "Investor" type
2. Login → Auto-redirect to Investor Dashboard
3. Browse Marketplace
4. Select invoice → Invest amount
5. Track returns in Dashboard

## 🌐 Blockchain Network

```
Network: Involedger Mainnet (Polygon Simulated)
Chain ID: 137
Gas Price: 30 Gwei
Block Time: ~2 seconds
```

## 🔄 Transaction Flow

1. **Minting:**
   ```
   MSME → Submit Invoice
   → Smart Contract Mints NFT
   → Blockchain Records Ownership
   → Transaction Hash Generated
   ```

2. **Investing:**
   ```
   Investor → Select NFT
   → Enter Amount
   → Escrow Contract Created
   → Funds Locked On-Chain
   → Investor Mapping Updated
   ```

3. **Payout:**
   ```
   Invoice Due Date
   → Oracle Confirms Payment
   → Payout Contract Triggered
   → Returns Calculated (8%)
   → Distributed to All Investors
   ```


## 🛠️ Technology Stack

- **Backend:** Flask 3.0 (Python)
- **Frontend:** HTML5, CSS3, JavaScript
- **Blockchain:** Custom simulator (production: Web3.py)
- **Session:** Flask server-side sessions
- **Security:** SHA-256 password hashing

