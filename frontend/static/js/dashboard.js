/**
 * Zaryab SecureAuth Sentinel
 * Frontend Logic - Dashboard & Security Events
 */

document.addEventListener('DOMContentLoaded', () => {
    console.log("Zaryab SecureAuth Sentinel: System Monitoring Active");

    // Simulate real-time incident updates
    const logContainer = document.querySelector('tbody');
    
    if (logContainer) {
        setInterval(() => {
            const timestamp = new Date().toLocaleTimeString();
            console.log(`[${timestamp}] Heartbeat: Checking for new security events...`);
        }, 5000);
    }

    // Handle Logout Redirect (Placeholder)
    const logoutBtn = document.querySelector('.btn-primary');
    if (logoutBtn && logoutBtn.textContent === 'LOGOUT') {
        logoutBtn.addEventListener('click', () => {
            alert("System Access Revoked. Securely logging out...");
            window.location.href = 'login.html';
        });
    }
});