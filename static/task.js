// Simple typing effect for the status
document.addEventListener('DOMContentLoaded', () => {
    const status = document.querySelector('.status');
    const text = status.innerText;
    status.innerText = '';
    
    let i = 0;
    function typeEffect() {
        if (i < text.length) {
            status.innerHTML += text.charAt(i);
            i++;
            setTimeout(typeEffect, 50);
        }
    }
    typeEffect();
});

// Sound effect simulation on button click
document.getElementById('add-btn').addEventListener('click', () => {
    console.log("Mission Logged into Redis...");
    // Yahan tum chaho toh ek chota beep sound add kar sakte ho
});