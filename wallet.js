// Wallet Connection Handler for InvoLedger

let currentWallet = null;
let web3Provider = null;
let isConnected = false;

// Toggle Wallet Modal
function toggleWalletModal() {
    const modal = document.getElementById('walletModal');
    modal.classList.toggle('active');
}

// MetaMask Connection
async function connectMetaMask() {
    try {
        if (typeof window.ethereum !== 'undefined') {
            const accounts = await window.ethereum.request({ 
                method: 'eth_requestAccounts' 
            });
            
            currentWallet = accounts[0];
            await saveWalletToSession(currentWallet, 'MetaMask');
            showConnectedWallet(currentWallet);
        } else {
            alert('MetaMask is not installed! Please install MetaMask extension.');
        }
    } catch (error) {
        console.error('MetaMask connection failed:', error);
        alert('Failed to connect MetaMask: ' + error.message);
    }
}

// WalletConnect Connection
async function connectWalletConnect() {
    alert('WalletConnect integration coming soon! For now, use MetaMask or Simulate option.');
}

// Coinbase Wallet Connection
async function connectCoinbase() {
    alert('Coinbase Wallet integration coming soon! For now, use MetaMask or Simulate option.');
}

// Simulate Wallet (for demo/testing)
async function simulateWallet() {
    const walletAddress = '0x' + Array.from({length: 40}, () => 
        Math.floor(Math.random() * 16).toString(16)).join('');
    
    currentWallet = walletAddress;
    await saveWalletToSession(walletAddress, 'Simulated');
    showConnectedWallet(walletAddress);
}

// Save wallet to backend session
async function saveWalletToSession(address, provider) {
    try {
        const response = await fetch('/api/wallet/connect', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ 
                wallet_address: address,
                provider: provider
            })
        });
        
        const data = await response.json();
        if (data.success) {
            isConnected = true;
        }
    } catch (error) {
        console.error('Failed to save wallet:', error);
    }
}

// Show Connected Wallet
function showConnectedWallet(address) {
    const shortAddress = address.substring(0, 6) + '...' + address.substring(38);
    
    // Update wallet button
    document.getElementById('walletStatus').textContent = shortAddress;
    document.getElementById('walletBtn').classList.add('connected');
    
    // Update modal content
    document.querySelector('.wallet-options').style.display = 'none';
    document.querySelector('.info-text').style.display = 'none';
    
    const connectedDiv = document.getElementById('connectedWallet');
    connectedDiv.style.display = 'block';
    document.getElementById('displayWalletAddress').textContent = address;
    
    // Close modal after 2 seconds
    setTimeout(() => {
        toggleWalletModal();
        location.reload(); // Refresh to update UI
    }, 2000);
}

// Disconnect Wallet
async function disconnectWallet() {
    try {
        await fetch('/api/wallet/disconnect', { method: 'POST' });
        currentWallet = null;
        isConnected = false;
        location.reload();
    } catch (error) {
        console.error('Failed to disconnect:', error);
    }
}

// Get Current Wallet
function getCurrentWallet() {
    return currentWallet;
}

// Check if wallet is connected
function isWalletConnected() {
    return isConnected;
}

// Listen for account changes (MetaMask)
if (typeof window.ethereum !== 'undefined') {
    window.ethereum.on('accountsChanged', function (accounts) {
        if (accounts.length === 0) {
            disconnectWallet();
        } else {
            currentWallet = accounts[0];
            saveWalletToSession(currentWallet, 'MetaMask');
            location.reload();
        }
    });
    
    window.ethereum.on('chainChanged', function () {
        location.reload();
    });
}

// Initialize on page load
window.addEventListener('load', async () => {
    // Check if wallet was previously connected
    try {
        const response = await fetch('/api/wallet/status');
        const data = await response.json();
        
        if (data.connected) {
            currentWallet = data.wallet_address;
            isConnected = true;
            
            const shortAddress = currentWallet.substring(0, 6) + '...' + currentWallet.substring(38);
            document.getElementById('walletStatus').textContent = shortAddress;
        }
    } catch (error) {
        console.error('Failed to check wallet status:', error);
    }
});
