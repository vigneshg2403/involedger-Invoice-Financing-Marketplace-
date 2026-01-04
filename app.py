from flask import Flask, request, jsonify, render_template, session, redirect, url_for
from flask_cors import CORS
from datetime import datetime, timedelta
import json
import hashlib
import secrets
import random
from functools import wraps

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
CORS(app)

# ============================================================================
# BLOCKCHAIN NETWORK SIMULATOR
# ============================================================================

class BlockchainNetwork:
    """Enhanced Blockchain Network - Involedger Mainnet"""
    
    def __init__(self):
        self.network_id = "involedger-mainnet"
        self.chain_id = 137
        self.block_number = 10000
        self.gas_price = 30
        
        self.invoice_nfts = {}
        self.escrow_contracts = {}
        self.wallet_registry = {}
        self.investor_mappings = {}
        self.nft_to_investors = {}
        self.transaction_log = []
        
        self.nft_counter = 1000
        self.escrow_counter = 5000
        
        print(f"🔗 Blockchain Network Initialized: {self.network_id}")
    
    def generate_wallet_address(self):
        random_data = secrets.token_bytes(32)
        return '0x' + hashlib.sha256(random_data).hexdigest()[:40]
    
    def generate_transaction_hash(self):
        random_data = str(datetime.now()) + secrets.token_hex(16)
        return '0x' + hashlib.sha256(random_data.encode()).hexdigest()
    
    def generate_nft_id(self):
        self.nft_counter += 1
        return self.nft_counter
    
    def generate_escrow_address(self):
        self.escrow_counter += 1
        address_hash = hashlib.sha256(str(self.escrow_counter).encode()).hexdigest()
        return '0x' + address_hash[:40]
    
    def mine_block(self):
        self.block_number += 1
        return self.block_number
    
    def register_wallet(self, wallet_address, owner_name, wallet_type):
        self.wallet_registry[wallet_address] = {
            'address': wallet_address,
            'owner_name': owner_name,
            'type': wallet_type,
            'registered_at': datetime.now().isoformat(),
            'balance': 100.0,
            'nonce': 0
        }
    
    def get_wallet_info(self, wallet_address):
        return self.wallet_registry.get(wallet_address)
    
    def mint_invoice_nft(self, invoice_data):
        nft_id = self.generate_nft_id()
        tx_hash = self.generate_transaction_hash()
        block_number = self.mine_block()
        risk_score = self._calculate_risk_score(invoice_data)
        
        nft_record = {
            'nft_id': nft_id,
            'token_uri': f'ipfs://involedger/nft/{nft_id}',
            'invoice_number': invoice_data['invoice_number'],
            'buyer_name': invoice_data['buyer_name'],
            'amount': invoice_data['amount'],
            'due_date': invoice_data['due_date'],
            'description': invoice_data['description'],
            'msme_wallet': invoice_data['msme_wallet'],
            'msme_name': invoice_data.get('msme_name', 'Unknown'),
            'risk_score': risk_score,
            'minted_at': datetime.now().isoformat(),
            'block_number': block_number,
            'status': 'Active',
            'funded_amount': 0,
            'funding_percentage': 0,
            'investor_count': 0
        }
        
        self.invoice_nfts[nft_id] = nft_record
        self.nft_to_investors[nft_id] = []
        
        self._log_transaction('NFT_MINT', {
            'nft_id': nft_id,
            'msme_wallet': invoice_data['msme_wallet'],
            'amount': invoice_data['amount'],
            'tx_hash': tx_hash,
            'block_number': block_number,
            'gas_used': 150000
        })
        
        return {
            'success': True,
            'nft_id': nft_id,
            'transaction_hash': tx_hash,
            'block_number': block_number,
            'risk_score': risk_score,
            'token_uri': nft_record['token_uri']
        }
    
    def create_escrow_and_invest(self, nft_id, investor_wallet, amount, investor_name):
        if nft_id not in self.invoice_nfts:
            return {'success': False, 'message': 'Invoice NFT not found'}
        
        invoice = self.invoice_nfts[nft_id]
        
        if invoice['funded_amount'] + amount > invoice['amount']:
            return {'success': False, 'message': 'Investment exceeds required amount'}
        
        escrow_address = self.generate_escrow_address()
        tx_hash = self.generate_transaction_hash()
        block_number = self.mine_block()
        
        escrow_data = {
            'escrow_address': escrow_address,
            'nft_id': nft_id,
            'investor_wallet': investor_wallet,
            'investor_name': investor_name,
            'locked_amount': amount,
            'created_at': datetime.now().isoformat(),
            'block_number': block_number,
            'status': 'Locked',
            'lock_period': 90,
            'release_conditions': {
                'trigger': 'invoice_payment_confirmed',
                'beneficiary': investor_wallet,
                'return_rate': 1.08,
                'minimum_lock_period': 30
            }
        }
        
        self.escrow_contracts[escrow_address] = escrow_data
        
        if investor_wallet not in self.investor_mappings:
            self.investor_mappings[investor_wallet] = []
        
        self.investor_mappings[investor_wallet].append({
            'nft_id': nft_id,
            'escrow_address': escrow_address,
            'amount': amount,
            'invested_at': datetime.now().isoformat(),
            'invoice_number': invoice['invoice_number']
        })
        
        self.nft_to_investors[nft_id].append({
            'investor_wallet': investor_wallet,
            'investor_name': investor_name,
            'amount': amount,
            'escrow_address': escrow_address,
            'invested_at': datetime.now().isoformat()
        })
        
        invoice['funded_amount'] += amount
        invoice['funding_percentage'] = (invoice['funded_amount'] / invoice['amount'] * 100)
        invoice['investor_count'] = len(self.nft_to_investors[nft_id])
        
        if invoice['funded_amount'] >= invoice['amount']:
            invoice['status'] = 'Fully Funded'
        
        self._log_transaction('ESCROW_CREATE', {
            'escrow_address': escrow_address,
            'investor_wallet': investor_wallet,
            'nft_id': nft_id,
            'amount': amount,
            'tx_hash': tx_hash,
            'block_number': block_number,
            'gas_used': 200000
        })
        
        return {
            'success': True,
            'escrow_address': escrow_address,
            'transaction_hash': tx_hash,
            'block_number': block_number
        }
    
    def trigger_payout(self, nft_id):
        if nft_id not in self.invoice_nfts:
            return {'success': False, 'message': 'Invoice NFT not found'}
        
        invoice = self.invoice_nfts[nft_id]
        investors = self.nft_to_investors[nft_id]
        
        payouts = []
        
        for investor_data in investors:
            investor_wallet = investor_data['investor_wallet']
            invested_amount = investor_data['amount']
            escrow_address = investor_data['escrow_address']
            
            payout_amount = invested_amount * 1.08
            
            if escrow_address in self.escrow_contracts:
                self.escrow_contracts[escrow_address]['status'] = 'Released'
                self.escrow_contracts[escrow_address]['payout_amount'] = payout_amount
                self.escrow_contracts[escrow_address]['released_at'] = datetime.now().isoformat()
            
            if investor_wallet in self.wallet_registry:
                self.wallet_registry[investor_wallet]['balance'] += payout_amount
            
            tx_hash = self.generate_transaction_hash()
            block_number = self.mine_block()
            
            self._log_transaction('PAYOUT', {
                'investor_wallet': investor_wallet,
                'nft_id': nft_id,
                'payout_amount': payout_amount,
                'tx_hash': tx_hash,
                'block_number': block_number,
                'gas_used': 100000
            })
            
            payouts.append({
                'investor': investor_wallet,
                'investor_name': investor_data['investor_name'],
                'amount': payout_amount,
                'tx_hash': tx_hash
            })
        
        invoice['status'] = 'Paid Out'
        
        return {
            'success': True,
            'payouts': payouts
        }
    
    def get_invoice_by_nft_id(self, nft_id):
        return self.invoice_nfts.get(nft_id)
    
    def get_invoices_by_wallet(self, wallet_address):
        return [inv for inv in self.invoice_nfts.values() 
                if inv['msme_wallet'] == wallet_address]
    
    def get_investments_by_wallet(self, wallet_address):
        if wallet_address not in self.investor_mappings:
            return []
        
        investments = []
        for inv_record in self.investor_mappings[wallet_address]:
            nft_id = inv_record['nft_id']
            invoice = self.invoice_nfts.get(nft_id)
            
            if invoice:
                escrow = self.escrow_contracts.get(inv_record['escrow_address'], {})
                investments.append({
                    'nft_id': nft_id,
                    'invoice_number': invoice['invoice_number'],
                    'buyer_name': invoice['buyer_name'],
                    'amount': inv_record['amount'],
                    'escrow_address': inv_record['escrow_address'],
                    'investment_date': inv_record['invested_at'],
                    'due_date': invoice['due_date'],
                    'status': escrow.get('status', 'Unknown'),
                    'expected_return': inv_record['amount'] * 1.08
                })
        
        return investments
    
    def get_all_active_invoices(self):
        return [inv for inv in self.invoice_nfts.values() 
                if inv['status'] in ['Active', 'Fully Funded']]
    
    def get_network_stats(self):
        total_value_locked = sum(escrow['locked_amount'] 
                                 for escrow in self.escrow_contracts.values() 
                                 if escrow['status'] == 'Locked')
        
        return {
            'network_id': self.network_id,
            'chain_id': self.chain_id,
            'current_block': self.block_number,
            'total_nfts': len(self.invoice_nfts),
            'total_escrows': len(self.escrow_contracts),
            'total_transactions': len(self.transaction_log),
            'total_value_locked': total_value_locked,
            'active_wallets': len(self.wallet_registry),
            'gas_price': f'{self.gas_price} Gwei'
        }
    
    def _calculate_risk_score(self, invoice_data):
        score = 75
        
        if invoice_data['amount'] > 50:
            score -= 10
        elif invoice_data['amount'] < 10:
            score += 10
        
        try:
            due_date = datetime.strptime(invoice_data['due_date'], '%Y-%m-%d')
            days_until_due = (due_date - datetime.now()).days
            
            if days_until_due < 30:
                score += 5
            elif days_until_due > 90:
                score -= 5
        except:
            pass
        
        score += random.randint(-5, 10)
        
        return max(30, min(95, score))
    
    def _log_transaction(self, tx_type, data):
        log_entry = {
            'type': tx_type,
            'timestamp': datetime.now().isoformat(),
            'block_number': data.get('block_number', self.block_number),
            'tx_hash': data.get('tx_hash', self.generate_transaction_hash()),
            'gas_used': data.get('gas_used', 0),
            'data': data
        }
        self.transaction_log.append(log_entry)

blockchain = BlockchainNetwork()

# ============================================================================
# USER AUTHENTICATION
# ============================================================================

users_db = {}

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def investor_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        user = users_db.get(session['user_id'])
        if not user or user['user_type'] != 'investor':
            return jsonify({'success': False, 'message': 'Investor access required'}), 403
        return f(*args, **kwargs)
    return decorated_function

def msme_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        user = users_db.get(session['user_id'])
        if not user or user['user_type'] != 'msme':
            return jsonify({'success': False, 'message': 'MSME access required'}), 403
        return f(*args, **kwargs)
    return decorated_function

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/api/register', methods=['POST'])
def api_register():
    data = request.json
    
    required_fields = ['username', 'password', 'user_type', 'full_name', 'email']
    if not all(field in data for field in required_fields):
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400
    
    if data['username'] in [u['username'] for u in users_db.values()]:
        return jsonify({'success': False, 'message': 'Username already exists'}), 400
    
    wallet_address = blockchain.generate_wallet_address()
    blockchain.register_wallet(wallet_address, data['full_name'], data['user_type'])
    
    user_id = secrets.token_hex(16)
    users_db[user_id] = {
        'user_id': user_id,
        'username': data['username'],
        'password': hashlib.sha256(data['password'].encode()).hexdigest(),
        'user_type': data['user_type'],
        'full_name': data['full_name'],
        'email': data['email'],
        'company_name': data.get('company_name', ''),
        'wallet_address': wallet_address,
        'created_at': datetime.now().isoformat()
    }
    
    return jsonify({
        'success': True,
        'message': 'Registration successful',
        'wallet_address': wallet_address
    })

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.json
    
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({'success': False, 'message': 'Username and password required'}), 400
    
    user = None
    for u in users_db.values():
        if u['username'] == username:
            user = u
            break
    
    if not user:
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401
    
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    if user['password'] != password_hash:
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401
    
    session['user_id'] = user['user_id']
    session['username'] = user['username']
    session['user_type'] = user['user_type']
    session['wallet_address'] = user['wallet_address']
    
    return jsonify({
        'success': True,
        'message': 'Login successful',
        'user_type': user['user_type'],
        'wallet_address': user['wallet_address']
    })

@app.route('/api/logout', methods=['POST'])
def api_logout():
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully'})

@app.route('/api/check-session', methods=['GET'])
def check_session():
    if 'user_id' in session:
        user = users_db.get(session['user_id'])
        return jsonify({
            'logged_in': True,
            'user_type': user['user_type'],
            'username': user['username'],
            'wallet_address': user['wallet_address'],
            'full_name': user['full_name']
        })
    return jsonify({'logged_in': False})

@app.route('/msme-dashboard')
@login_required
@msme_required
def msme_dashboard():
    return render_template('msme_dashboard.html')

@app.route('/api/mint-invoice', methods=['POST'])
@msme_required
def mint_invoice():
    data = request.json
    user = users_db.get(session['user_id'])
    
    data['msme_wallet'] = user['wallet_address']
    data['msme_name'] = user['full_name']
    
    result = blockchain.mint_invoice_nft(data)
    return jsonify(result)

@app.route('/api/my-invoices', methods=['GET'])
@msme_required
def get_my_invoices():
    user = users_db.get(session['user_id'])
    invoices = blockchain.get_invoices_by_wallet(user['wallet_address'])
    
    return jsonify({
        'success': True,
        'invoices': invoices
    })

@app.route('/investor-dashboard')
@login_required
@investor_required
def investor_dashboard():
    return render_template('investor_dashboard.html')

@app.route('/api/my-investments', methods=['GET'])
@investor_required
def get_my_investments():
    user = users_db.get(session['user_id'])
    investments = blockchain.get_investments_by_wallet(user['wallet_address'])
    
    return jsonify({
        'success': True,
        'investments': investments
    })

@app.route('/marketplace')
@login_required
def marketplace():
    return render_template('marketplace.html')

@app.route('/api/marketplace', methods=['GET'])
def get_marketplace():
    invoices = blockchain.get_all_active_invoices()
    
    return jsonify({
        'success': True,
        'invoices': invoices
    })

@app.route('/api/invoice/<int:nft_id>', methods=['GET'])
def get_invoice_details(nft_id):
    invoice = blockchain.get_invoice_by_nft_id(nft_id)
    
    if not invoice:
        return jsonify({'success': False, 'message': 'Invoice not found'}), 404
    
    investors = blockchain.nft_to_investors.get(nft_id, [])
    
    return jsonify({
        'success': True,
        'invoice': invoice,
        'investors': investors
    })

@app.route('/api/invest', methods=['POST'])
@investor_required
def make_investment():
    data = request.json
    user = users_db.get(session['user_id'])
    
    result = blockchain.create_escrow_and_invest(
        data['nft_id'],
        user['wallet_address'],
        data['amount'],
        user['full_name']
    )
    
    return jsonify(result)

@app.route('/wallet')
@login_required
def wallet():
    return render_template('wallet.html')

@app.route('/api/wallet-info', methods=['GET'])
@login_required
def get_wallet_info():
    user = users_db.get(session['user_id'])
    wallet_info = blockchain.get_wallet_info(user['wallet_address'])
    
    if not wallet_info:
        return jsonify({'success': False, 'message': 'Wallet not found'}), 404
    
    transactions = [tx for tx in blockchain.transaction_log 
                   if user['wallet_address'] in str(tx.get('data', {}))]
    
    return jsonify({
        'success': True,
        'wallet': wallet_info,
        'transactions': transactions[-10:]
    })

@app.route('/api/blockchain-stats', methods=['GET'])
def blockchain_stats():
    stats = blockchain.get_network_stats()
    
    return jsonify({
        'success': True,
        'stats': stats
    })

@app.route('/api/trigger-payout/<int:nft_id>', methods=['POST'])
def trigger_payout(nft_id):
    result = blockchain.trigger_payout(nft_id)
    return jsonify(result)

if __name__ == '__main__':
    print("""
    ╔══════════════════════════════════════════════════════════════════════╗
    ║                         INVOLEDGER                                   ║
    ║          Decentralized Invoice Financing Marketplace                 ║
    ╚══════════════════════════════════════════════════════════════════════╝
    
    🌐 Server: http://localhost:5000
    🔗 Network: Involedger Mainnet (Polygon)
    
    📊 Demo Accounts:
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    MSME: demo_msme / msme123
    Investor: demo_investor / investor123
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    """)
    
    # Create demo accounts
    demo_msme_wallet = blockchain.generate_wallet_address()
    blockchain.register_wallet(demo_msme_wallet, "Demo MSME Company", "msme")
    
    demo_investor_wallet = blockchain.generate_wallet_address()
    blockchain.register_wallet(demo_investor_wallet, "Demo Investor", "investor")
    
    users_db['demo_msme_id'] = {
        'user_id': 'demo_msme_id',
        'username': 'demo_msme',
        'password': hashlib.sha256('msme123'.encode()).hexdigest(),
        'user_type': 'msme',
        'full_name': 'Demo MSME Company',
        'email': 'msme@demo.com',
        'company_name': 'Demo MSME Ltd',
        'wallet_address': demo_msme_wallet,
        'created_at': datetime.now().isoformat()
    }
    
    users_db['demo_investor_id'] = {
        'user_id': 'demo_investor_id',
        'username': 'demo_investor',
        'password': hashlib.sha256('investor123'.encode()).hexdigest(),
        'user_type': 'investor',
        'full_name': 'Demo Investor',
        'email': 'investor@demo.com',
        'company_name': 'Demo Investment Fund',
        'wallet_address': demo_investor_wallet,
        'created_at': datetime.now().isoformat()
    }
    
    # Create demo invoices
    demo_invoices = [
        {
            'invoice_number': 'INV-2025-001',
            'buyer_name': 'TechCorp Industries',
            'amount': 15.5,
            'due_date': (datetime.now() + timedelta(days=30)).strftime('%Y-%m-%d'),
            'description': 'Software development services',
            'msme_wallet': demo_msme_wallet,
            'msme_name': 'Demo MSME Company'
        },
        {
            'invoice_number': 'INV-2025-002',
            'buyer_name': 'Global Manufacturing',
            'amount': 28.0,
            'due_date': (datetime.now() + timedelta(days=45)).strftime('%Y-%m-%d'),
            'description': 'Industrial equipment',
            'msme_wallet': demo_msme_wallet,
            'msme_name': 'Demo MSME Company'
        }
    ]
    
    for invoice in demo_invoices:
        blockchain.mint_invoice_nft(invoice)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
