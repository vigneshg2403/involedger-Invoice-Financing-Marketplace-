// Blockchain Interaction Handler for InvoLedger

const POLYGON_MUMBAI_CHAIN_ID = '0x13881'; // 80001 in decimal
const POLYGON_MUMBAI_RPC = 'https://rpc-mumbai.maticvigil.com';

// Contract addresses (update after deployment)
const INVOICE_NFT_CONTRACT = '0x...'; // Update with deployed address
const ESCROW_CONTRACT = '0x...'; // Update with deployed address

// Check and switch to Polygon Mumbai
async function ensurePolygonNetwork() {
    if (typeof window.ethereum !== 'undefined') {
        try {
            const chainId = await window.ethereum.request({ method: 'eth_chainId' });
            
            if (chainId !== POLYGON_MUMBAI_CHAIN_ID) {
                try {
                    await window.ethereum.request({
                        method: 'wallet_switchEthereumChain',
                        params: [{ chainId: POLYGON_MUMBAI_CHAIN_ID }],
                    });
                } catch (switchError) {
                    // Chain not added, add it
                    if (switchError.code === 4902) {
                        await window.ethereum.request({
                            method: 'wallet_addEthereumChain',
                            params: [{
                                chainId: POLYGON_MUMBAI_CHAIN_ID,
                                chainName: 'Polygon Mumbai Testnet',
                                nativeCurrency: {
                                    name: 'MATIC',
                                    symbol: 'MATIC',
                                    decimals: 18
                                },
                                rpcUrls: [POLYGON_MUMBAI_RPC],
                                blockExplorerUrls: ['https://mumbai.polygonscan.com/']
                            }]
                        });
                    }
                }
            }
            return true;
        } catch (error) {
            console.error('Network switch failed:', error);
            return false;
        }
    }
    return false;
}

// Mint Invoice NFT on blockchain
async function mintInvoiceNFT(invoiceData) {
    try {
        // Ensure correct network
        const networkOk = await ensurePolygonNetwork();
        if (!networkOk) {
            throw new Error('Please switch to Polygon Mumbai Testnet');
        }
        
        // In production, call actual smart contract
        // For now, simulate blockchain transaction
        const txHash = '0x' + Array.from({length: 64}, () => 
            Math.floor(Math.random() * 16).toString(16)).join('');
        
        return {
            success: true,
            transactionHash: txHash,
            status: 'Transaction sent to blockchain'
        };
    } catch (error) {
        console.error('Blockchain minting failed:', error);
        return {
            success: false,
            error: error.message
        };
    }
}

// Create investment transaction
async function createInvestmentTransaction(nftId, amount) {
    try {
        const networkOk = await ensurePolygonNetwork();
        if (!networkOk) {
            throw new Error('Please switch to Polygon Mumbai Testnet');
        }
        
        // Simulate blockchain transaction
        const txHash = '0x' + Array.from({length: 64}, () => 
            Math.floor(Math.random() * 16).toString(16)).join('');
        
        return {
            success: true,
            transactionHash: txHash,
            escrowAddress: '0x' + Array.from({length: 40}, () => 
                Math.floor(Math.random() * 16).toString(16)).join('')
        };
    } catch (error) {
        console.error('Investment transaction failed:', error);
        return {
            success: false,
            error: error.message
        };
    }
}

// Get blockchain transaction receipt
async function getTransactionReceipt(txHash) {
    try {
        // In production, use Web3.js to get receipt
        // For simulation, return mock data
        return {
            transactionHash: txHash,
            blockNumber: Math.floor(Math.random() * 1000000),
            gasUsed: 21000,
            status: 'success'
        };
    } catch (error) {
        console.error('Failed to get receipt:', error);
        return null;
    }
}

// Format blockchain address
function formatAddress(address) {
    if (!address) return '';
    return address.substring(0, 6) + '...' + address.substring(38);
}

// Get blockchain explorer URL
function getExplorerUrl(txHash) {
    return `https://mumbai.polygonscan.com/tx/${txHash}`;
}

// Verify wallet signature
async function verifyWalletSignature(message) {
    try {
        if (typeof window.ethereum !== 'undefined') {
            const accounts = await window.ethereum.request({ method: 'eth_accounts' });
            if (accounts.length === 0) {
                throw new Error('No wallet connected');
            }
            
            const signature = await window.ethereum.request({
                method: 'personal_sign',
                params: [message, accounts[0]]
            });
            
            return {
                success: true,
                signature: signature,
                address: accounts[0]
            };
        }
        throw new Error('Ethereum provider not found');
    } catch (error) {
        console.error('Signature verification failed:', error);
        return {
            success: false,
            error: error.message
        };
    }
}

// Get wallet balance
async function getWalletBalance(address) {
    try {
        if (typeof window.ethereum !== 'undefined') {
            const balance = await window.ethereum.request({
                method: 'eth_getBalance',
                params: [address, 'latest']
            });
            
            // Convert from Wei to ETH
            const ethBalance = parseInt(balance, 16) / (10 ** 18);
            return ethBalance.toFixed(4);
        }
        return '0.0000';
    } catch (error) {
        console.error('Failed to get balance:', error);
        return '0.0000';
    }
}

// Export functions
window.blockchainUtils = {
    ensurePolygonNetwork,
    mintInvoiceNFT,
    createInvestmentTransaction,
    getTransactionReceipt,
    formatAddress,
    getExplorerUrl,
    verifyWalletSignature,
    getWalletBalance
};
