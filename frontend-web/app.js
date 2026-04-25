const API_URL = 'http://localhost:5000/api';
let currentUser = null;
let currentTransactionType = 'expense';
let spendingChart = null;
let categoryChart = null;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    checkAuth();
    setupEventListeners();
    setTodayDate();
    updateGreeting();
});

function setupEventListeners() {
    document.getElementById('login-form').addEventListener('submit', handleLogin);
    document.getElementById('register-form').addEventListener('submit', handleRegister);
    document.getElementById('transaction-form').addEventListener('submit', handleAddTransaction);
    document.getElementById('goal-form').addEventListener('submit', handleAddGoal);
}

function setTodayDate() {
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('tx-date').value = today;
}

function updateGreeting() {
    const hour = new Date().getHours();
    let greeting = 'Good Morning';
    if (hour >= 12 && hour < 17) greeting = 'Good Afternoon';
    else if (hour >= 17) greeting = 'Good Evening';
    
    const greetingEl = document.getElementById('greeting-time');
    if (greetingEl) greetingEl.textContent = greeting;
}

// Auth Functions
async function handleLogin(e) {
    e.preventDefault();
    const email = document.getElementById('login-email').value;
    const password = document.getElementById('login-password').value;

    try {
        const response = await fetch(`${API_URL}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            credentials: 'include',
            body: JSON.stringify({ email, password })
        });

        const data = await response.json();
        
        if (response.ok) {
            localStorage.setItem('accessToken', data.accessToken);
            currentUser = data.user;
            showScreen('dashboard-screen');
            loadDashboard();
            showNotification('Welcome back! 👋', 'success');
        } else {
            showNotification(data.error || 'Login failed', 'error');
        }
    } catch (error) {
        showNotification('Error connecting to server', 'error');
        console.error(error);
    }
}

async function handleRegister(e) {
    e.preventDefault();
    const name = document.getElementById('register-name').value;
    const email = document.getElementById('register-email').value;
    const password = document.getElementById('register-password').value;

    try {
        const response = await fetch(`${API_URL}/auth/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            credentials: 'include',
            body: JSON.stringify({ name, email, password })
        });

        const data = await response.json();
        
        if (response.ok) {
            localStorage.setItem('accessToken', data.accessToken);
            currentUser = data.user;
            showScreen('dashboard-screen');
            loadDashboard();
            showNotification('Account created successfully! 🎉', 'success');
        } else {
            showNotification(data.error || 'Registration failed', 'error');
        }
    } catch (error) {
        showNotification('Error connecting to server', 'error');
        console.error(error);
    }
}

function checkAuth() {
    const token = localStorage.getItem('accessToken');
    if (token) {
        fetchUserData();
    } else {
        showScreen('login-screen');
    }
}

async function fetchUserData() {
    try {
        const response = await apiCall('/auth/me');
        if (response.ok) {
            const data = await response.json();
            currentUser = data.user;
            showScreen('dashboard-screen');
            loadDashboard();
        } else {
            localStorage.removeItem('accessToken');
            showScreen('login-screen');
        }
    } catch (error) {
        localStorage.removeItem('accessToken');
        showScreen('login-screen');
    }
}

function logout() {
    localStorage.removeItem('accessToken');
    currentUser = null;
    showScreen('login-screen');
    showNotification('Logged out successfully', 'success');
}

// API Helper
async function apiCall(endpoint, options = {}) {
    const token = localStorage.getItem('accessToken');
    const headers = {
        'Content-Type': 'application/json',
        ...options.headers
    };
    
    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }

    return fetch(`${API_URL}${endpoint}`, {
        ...options,
        headers,
        credentials: 'include'
    });
}

// Dashboard Functions
async function loadDashboard() {
    updateUserInfo();
    await loadTransactions();
    await loadGoals();
}

function updateUserInfo() {
    if (!currentUser) return;
    
    document.getElementById('user-name').textContent = currentUser.name;
    document.getElementById('user-xp').textContent = currentUser.xp || 0;
    document.getElementById('user-streak').textContent = currentUser.streak || 0;
    
    // Profile screen
    document.getElementById('profile-name').textContent = currentUser.name;
    document.getElementById('profile-email').textContent = currentUser.email;
    document.getElementById('profile-xp').textContent = currentUser.xp || 0;
    document.getElementById('profile-streak').textContent = currentUser.streak || 0;
    document.getElementById('profile-initial').textContent = currentUser.name.charAt(0).toUpperCase();
    
    // Calculate level
    const level = Math.floor((currentUser.xp || 0) / 100) + 1;
    const levelEl = document.getElementById('user-level');
    if (levelEl) levelEl.textContent = level;
}

async function loadTransactions() {
    try {
        const response = await apiCall('/transactions');
        const data = await response.json();
        
        if (response.ok) {
            displayTransactions(data.transactions);
            updateBalance(data.total_income, data.total_expense);
            updateAnalytics(data.transactions);
            createSpendingChart(data.transactions);
        }
    } catch (error) {
        console.error('Error loading transactions:', error);
    }
}

function displayTransactions(transactions) {
    const list = document.getElementById('transactions-list');
    
    if (transactions.length === 0) {
        list.innerHTML = '<p style="color: var(--text-secondary); text-align: center; padding: 40px;">No transactions yet. Add your first transaction! 💰</p>';
        return;
    }
    
    list.innerHTML = transactions.slice(0, 10).map(tx => `
        <div class="transaction-item">
            <div class="tx-info">
                <h4>${getCategoryEmoji(tx.category)} ${tx.category}</h4>
                <p>${tx.note || 'No note'} • ${formatDate(tx.date)}</p>
            </div>
            <div class="tx-amount ${tx.type}">
                ${tx.type === 'income' ? '+' : '-'}₹${tx.amount.toLocaleString()}
            </div>
        </div>
    `).join('');
}

function updateBalance(income, expense) {
    const balance = income - expense;
    document.getElementById('total-balance').textContent = balance.toLocaleString('en-IN', {minimumFractionDigits: 2, maximumFractionDigits: 2});
    
    const incomeEl = document.getElementById('monthly-income');
    const expenseEl = document.getElementById('monthly-expense');
    if (incomeEl) incomeEl.textContent = income.toLocaleString();
    if (expenseEl) expenseEl.textContent = expense.toLocaleString();
}

function updateAnalytics(transactions) {
    // Calculate average daily spending
    const expenses = transactions.filter(tx => tx.type === 'expense');
    const totalExpense = expenses.reduce((sum, tx) => sum + tx.amount, 0);
    const avgDaily = expenses.length > 0 ? totalExpense / 30 : 0;
    
    const avgEl = document.getElementById('avg-daily');
    if (avgEl) avgEl.textContent = avgDaily.toFixed(0);
    
    // Calculate savings rate
    const income = transactions.filter(tx => tx.type === 'income').reduce((sum, tx) => sum + tx.amount, 0);
    const savingsRate = income > 0 ? ((income - totalExpense) / income * 100) : 0;
    
    const rateEl = document.getElementById('savings-rate');
    if (rateEl) rateEl.textContent = Math.max(0, savingsRate).toFixed(1);
    
    // Update category breakdown
    updateCategoryBreakdown(expenses);
}

function updateCategoryBreakdown(expenses) {
    const categoryTotals = {};
    expenses.forEach(tx => {
        categoryTotals[tx.category] = (categoryTotals[tx.category] || 0) + tx.amount;
    });
    
    const sorted = Object.entries(categoryTotals).sort((a, b) => b[1] - a[1]);
    const topCategoriesEl = document.getElementById('top-categories');
    
    if (topCategoriesEl && sorted.length > 0) {
        topCategoriesEl.innerHTML = sorted.slice(0, 5).map(([category, amount]) => `
            <div class="category-item">
                <div class="category-info">
                    <span class="category-icon">${getCategoryEmoji(category)}</span>
                    <span class="category-name">${category}</span>
                </div>
                <span class="category-amount">₹${amount.toLocaleString()}</span>
            </div>
        `).join('');
    }
    
    // Update pie chart
    if (sorted.length > 0) {
        createCategoryChart(sorted);
    }
}

async function handleAddTransaction(e) {
    e.preventDefault();
    
    const amount = document.getElementById('tx-amount').value;
    const category = document.getElementById('tx-category').value;
    const note = document.getElementById('tx-note').value;
    const date = document.getElementById('tx-date').value;
    
    try {
        const response = await apiCall('/transactions', {
            method: 'POST',
            body: JSON.stringify({
                type: currentTransactionType,
                amount: parseFloat(amount),
                category,
                note,
                date
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            closeModal('add-transaction-modal');
            document.getElementById('transaction-form').reset();
            setTodayDate();
            loadTransactions();
            
            if (data.new_xp) {
                currentUser.xp = data.new_xp;
                updateUserInfo();
            }
            
            showNotification(`Transaction added! +${data.xp_earned} XP 🎉`, 'success');
        } else {
            showNotification(data.error || 'Failed to add transaction', 'error');
        }
    } catch (error) {
        showNotification('Error adding transaction', 'error');
        console.error(error);
    }
}

function quickAddTransaction(type) {
    currentTransactionType = type;
    document.querySelectorAll('.type-btn').forEach(btn => {
        btn.classList.remove('active');
        if (btn.dataset.type === type) {
            btn.classList.add('active');
        }
    });
    showModal('add-transaction-modal');
}

function selectType(type) {
    currentTransactionType = type;
    document.querySelectorAll('.type-btn').forEach(btn => {
        btn.classList.remove('active');
        if (btn.dataset.type === type) {
            btn.classList.add('active');
        }
    });
}

// Goals Functions
async function loadGoals() {
    try {
        const response = await apiCall('/goals');
        const data = await response.json();
        
        if (response.ok) {
            displayGoals(data.goals);
            updateGoalsSummary(data.goals);
        }
    } catch (error) {
        console.error('Error loading goals:', error);
    }
}

function displayGoals(goals) {
    const list = document.getElementById('goals-list');
    
    if (goals.length === 0) {
        list.innerHTML = '<p style="color: var(--text-secondary); text-align: center; padding: 40px;">No goals yet. Create your first goal! 🎯</p>';
        return;
    }
    
    list.innerHTML = goals.map(goal => {
        const progress = (goal.saved_amount / goal.target_amount) * 100;
        return `
            <div class="goal-card">
                <div class="goal-header">
                    <span class="goal-emoji">${goal.emoji}</span>
                    <span class="goal-name">${goal.name}</span>
                </div>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: ${Math.min(progress, 100)}%"></div>
                </div>
                <div class="goal-footer">
                    <span class="goal-amount">₹${goal.saved_amount.toLocaleString()} / ₹${goal.target_amount.toLocaleString()}</span>
                    <span class="goal-progress">${progress.toFixed(0)}%</span>
                </div>
            </div>
        `;
    }).join('');
    
    // Update profile goals count
    const goalsCountEl = document.getElementById('profile-goals');
    if (goalsCountEl) goalsCountEl.textContent = goals.length;
}

function updateGoalsSummary(goals) {
    const totalSaved = goals.reduce((sum, g) => sum + g.saved_amount, 0);
    const totalTarget = goals.reduce((sum, g) => sum + g.target_amount, 0);
    
    const savedEl = document.getElementById('total-saved');
    const targetEl = document.getElementById('total-target');
    
    if (savedEl) savedEl.textContent = totalSaved.toLocaleString();
    if (targetEl) targetEl.textContent = totalTarget.toLocaleString();
}

async function handleAddGoal(e) {
    e.preventDefault();
    
    const name = document.getElementById('goal-name').value;
    const target_amount = document.getElementById('goal-amount').value;
    const emoji = document.getElementById('goal-emoji').value;
    
    try {
        const response = await apiCall('/goals', {
            method: 'POST',
            body: JSON.stringify({
                name,
                target_amount: parseFloat(target_amount),
                emoji
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            closeModal('add-goal-modal');
            document.getElementById('goal-form').reset();
            loadGoals();
            
            if (data.new_xp) {
                currentUser.xp = data.new_xp;
                updateUserInfo();
            }
            
            showNotification(`Goal created! +${data.xp_earned} XP 🎉`, 'success');
        } else {
            showNotification(data.error || 'Failed to create goal', 'error');
        }
    } catch (error) {
        showNotification('Error creating goal', 'error');
        console.error(error);
    }
}

// Charts
function createSpendingChart(transactions = []) {
    const ctx = document.getElementById('spending-chart');
    if (!ctx) return;
    
    if (spendingChart) {
        spendingChart.destroy();
    }
    
    // Get period from selector
    const period = document.getElementById('chart-period')?.value || 'month';
    
    let labels = [];
    let data = [];
    
    if (period === 'week') {
        // Last 7 days
        labels = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
        data = getWeeklyData(transactions);
    } else if (period === 'month') {
        // Last 30 days grouped by week
        labels = ['Week 1', 'Week 2', 'Week 3', 'Week 4'];
        data = getMonthlyData(transactions);
    } else {
        // Last 12 months
        labels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
        data = getYearlyData(transactions);
    }
    
    spendingChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Spending',
                data: data,
                borderColor: '#EF4444',
                backgroundColor: 'rgba(239, 68, 68, 0.1)',
                tension: 0.4,
                fill: true
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: { display: false }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: { color: '#1E293B' },
                    ticks: { color: '#94A3B8' }
                },
                x: {
                    grid: { display: false },
                    ticks: { color: '#94A3B8' }
                }
            }
        }
    });
}

function getWeeklyData(transactions) {
    const today = new Date();
    const dayOfWeek = today.getDay() || 7; // Sunday = 7
    const monday = new Date(today);
    monday.setDate(today.getDate() - dayOfWeek + 1);
    
    const weekData = [0, 0, 0, 0, 0, 0, 0];
    
    transactions.filter(tx => tx.type === 'expense').forEach(tx => {
        const txDate = new Date(tx.date);
        const diffDays = Math.floor((txDate - monday) / (1000 * 60 * 60 * 24));
        if (diffDays >= 0 && diffDays < 7) {
            weekData[diffDays] += tx.amount;
        }
    });
    
    return weekData;
}

function getMonthlyData(transactions) {
    const today = new Date();
    const thirtyDaysAgo = new Date(today);
    thirtyDaysAgo.setDate(today.getDate() - 30);
    
    const weekData = [0, 0, 0, 0];
    
    transactions.filter(tx => tx.type === 'expense').forEach(tx => {
        const txDate = new Date(tx.date);
        if (txDate >= thirtyDaysAgo && txDate <= today) {
            const diffDays = Math.floor((today - txDate) / (1000 * 60 * 60 * 24));
            const weekIndex = Math.floor(diffDays / 7);
            if (weekIndex >= 0 && weekIndex < 4) {
                weekData[3 - weekIndex] += tx.amount;
            }
        }
    });
    
    return weekData;
}

function getYearlyData(transactions) {
    const today = new Date();
    const currentYear = today.getFullYear();
    const monthData = new Array(12).fill(0);
    
    transactions.filter(tx => tx.type === 'expense').forEach(tx => {
        const txDate = new Date(tx.date);
        if (txDate.getFullYear() === currentYear) {
            monthData[txDate.getMonth()] += tx.amount;
        }
    });
    
    return monthData;
}

function createCategoryChart(categoryData) {
    const ctx = document.getElementById('category-chart');
    if (!ctx) return;
    
    if (categoryChart) {
        categoryChart.destroy();
    }
    
    const labels = categoryData.map(([cat]) => cat);
    const data = categoryData.map(([, amount]) => amount);
    const colors = ['#EF4444', '#F59E0B', '#10B981', '#3B82F6', '#8B5CF6', '#EC4899'];
    
    categoryChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels,
            datasets: [{
                data: data,
                backgroundColor: colors.slice(0, data.length),
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: { color: '#94A3B8', padding: 15 }
                }
            }
        }
    });
}

// UI Functions
function showScreen(screenId) {
    document.querySelectorAll('.screen').forEach(screen => {
        screen.classList.remove('active');
    });
    document.getElementById(screenId).classList.add('active');
    
    // Update bottom nav active state
    document.querySelectorAll('.nav-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    
    // Load data for specific screens
    if (screenId === 'dashboard-screen') {
        loadDashboard();
        document.querySelectorAll('.nav-btn')[0]?.classList.add('active');
    } else if (screenId === 'goals-screen') {
        loadGoals();
        document.querySelectorAll('.nav-btn')[1]?.classList.add('active');
    } else if (screenId === 'analytics-screen') {
        loadTransactions();
        document.querySelectorAll('.nav-btn')[2]?.classList.add('active');
    } else if (screenId === 'profile-screen') {
        document.querySelectorAll('.nav-btn')[3]?.classList.add('active');
    }
}

function showModal(modalId) {
    document.getElementById(modalId).classList.add('active');
}

function closeModal(modalId) {
    document.getElementById(modalId).classList.remove('active');
}

function showNotification(message, type = 'info') {
    // Create toast element
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    
    const icon = type === 'success' ? '✅' : type === 'error' ? '❌' : 'ℹ️';
    toast.innerHTML = `
        <span class="toast-icon">${icon}</span>
        <span class="toast-message">${message}</span>
    `;
    
    document.body.appendChild(toast);
    
    // Trigger animation
    setTimeout(() => toast.classList.add('show'), 10);
    
    // Remove after 3 seconds
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// Helper Functions
function getCategoryEmoji(category) {
    const emojis = {
        food: '🍔',
        travel: '🚗',
        shopping: '🛍️',
        bills: '📄',
        entertainment: '🎬',
        health: '💊',
        salary: '💰',
        freelance: '💼',
        rent: '🏠',
        other: '📦'
    };
    return emojis[category.toLowerCase()] || '💰';
}

function formatDate(dateStr) {
    const date = new Date(dateStr);
    const today = new Date();
    const yesterday = new Date(today);
    yesterday.setDate(yesterday.getDate() - 1);
    
    if (date.toDateString() === today.toDateString()) return 'Today';
    if (date.toDateString() === yesterday.toDateString()) return 'Yesterday';
    
    return date.toLocaleDateString('en-IN', { month: 'short', day: 'numeric' });
}

function showAllTransactions() {
    showScreen('all-transactions-screen');
    loadAllTransactions();
}

async function loadAllTransactions() {
    try {
        const response = await apiCall('/transactions');
        const data = await response.json();
        
        if (response.ok) {
            displayAllTransactions(data.transactions);
        }
    } catch (error) {
        console.error('Error loading transactions:', error);
    }
}

function displayAllTransactions(transactions) {
    const list = document.getElementById('all-transactions-list');
    
    if (transactions.length === 0) {
        list.innerHTML = '<p style="color: var(--text-secondary); text-align: center; padding: 40px;">No transactions yet. Add your first transaction! 💰</p>';
        return;
    }
    
    list.innerHTML = transactions.map(tx => `
        <div class="transaction-item">
            <div class="tx-info">
                <h4>${getCategoryEmoji(tx.category)} ${tx.category}</h4>
                <p>${tx.note || 'No note'} • ${formatDate(tx.date)}</p>
            </div>
            <div class="tx-amount ${tx.type}">
                ${tx.type === 'income' ? '+' : '-'}₹${tx.amount.toLocaleString()}
            </div>
        </div>
    `).join('');
}

function updateChartPeriod() {
    // Reload transactions to update chart
    loadTransactions();
}


// AI Chatbot Functions
function toggleAIChat() {
    const container = document.getElementById('ai-chat-container');
    container.classList.toggle('active');
    
    if (container.classList.contains('active')) {
        document.getElementById('ai-chat-input').focus();
    }
}

function handleAIChatKeyPress(event) {
    if (event.key === 'Enter') {
        sendAIMessage();
    }
}

function sendAISuggestion(message) {
    document.getElementById('ai-chat-input').value = message;
    sendAIMessage();
}

async function sendAIMessage() {
    const input = document.getElementById('ai-chat-input');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Add user message to chat
    addAIMessage(message, 'user');
    input.value = '';
    
    // Show typing indicator
    showAITyping();
    
    try {
        const response = await apiCall('/chat/message', {
            method: 'POST',
            body: JSON.stringify({ message })
        });
        
        const data = await response.json();
        
        // Remove typing indicator
        removeAITyping();
        
        if (response.ok) {
            addAIMessage(data.response, 'bot');
        } else {
            addAIMessage('Sorry, I encountered an error. Please try again!', 'bot');
        }
    } catch (error) {
        removeAITyping();
        addAIMessage('Sorry, I\'m having trouble connecting. Please check if the backend is running!', 'bot');
        console.error('AI Chat error:', error);
    }
}

function addAIMessage(content, type) {
    const messagesContainer = document.getElementById('ai-chat-messages');
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `ai-message ${type}`;
    
    const avatar = document.createElement('div');
    avatar.className = 'ai-avatar';
    avatar.textContent = type === 'bot' ? '🤖' : '👤';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'ai-message-content';
    contentDiv.textContent = content;
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(contentDiv);
    
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function showAITyping() {
    const messagesContainer = document.getElementById('ai-chat-messages');
    
    const typingDiv = document.createElement('div');
    typingDiv.className = 'ai-message bot';
    typingDiv.id = 'ai-typing-indicator';
    
    const avatar = document.createElement('div');
    avatar.className = 'ai-avatar';
    avatar.textContent = '🤖';
    
    const typingContent = document.createElement('div');
    typingContent.className = 'ai-typing';
    typingContent.innerHTML = '<span></span><span></span><span></span>';
    
    typingDiv.appendChild(avatar);
    typingDiv.appendChild(typingContent);
    
    messagesContainer.appendChild(typingDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function removeAITyping() {
    const typingIndicator = document.getElementById('ai-typing-indicator');
    if (typingIndicator) {
        typingIndicator.remove();
    }
}


// Voice Assistant Features
let recognition = null;
let synthesis = window.speechSynthesis;
let isListening = false;

function initVoiceAssistant() {
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        recognition = new SpeechRecognition();
        recognition.continuous = false;
        recognition.interimResults = false;
        recognition.lang = 'en-US';
        
        recognition.onresult = function(event) {
            const transcript = event.results[0][0].transcript;
            document.getElementById('ai-chat-input').value = transcript;
            sendAIMessage();
            stopListening();
        };
        
        recognition.onerror = function(event) {
            console.error('Speech recognition error:', event.error);
            stopListening();
            showNotification('Voice recognition error. Please try again.', 'error');
        };
        
        recognition.onend = function() {
            stopListening();
        };
    }
}

function startListening() {
    if (!recognition) {
        initVoiceAssistant();
    }
    
    if (recognition && !isListening) {
        try {
            recognition.start();
            isListening = true;
            updateVoiceButton(true);
            showNotification('Listening... Speak now! 🎤', 'info');
        } catch (error) {
            console.error('Error starting recognition:', error);
        }
    }
}

function stopListening() {
    if (recognition && isListening) {
        recognition.stop();
        isListening = false;
        updateVoiceButton(false);
    }
}

function updateVoiceButton(listening) {
    const voiceBtn = document.getElementById('voice-btn');
    if (voiceBtn) {
        if (listening) {
            voiceBtn.classList.add('listening');
            voiceBtn.innerHTML = '<i class="fas fa-stop"></i>';
        } else {
            voiceBtn.classList.remove('listening');
            voiceBtn.innerHTML = '<i class="fas fa-microphone"></i>';
        }
    }
}

function speakResponse(text) {
    if (synthesis) {
        // Cancel any ongoing speech
        synthesis.cancel();
        
        // Create utterance
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.rate = 1.0;
        utterance.pitch = 1.0;
        utterance.volume = 1.0;
        utterance.lang = 'en-US';
        
        // Speak
        synthesis.speak(utterance);
    }
}

function toggleVoiceAssistant() {
    if (isListening) {
        stopListening();
    } else {
        startListening();
    }
}

// Initialize voice on page load
document.addEventListener('DOMContentLoaded', () => {
    initVoiceAssistant();
});

// Predictive Spending Analytics
async function loadPredictiveSpending() {
    try {
        const response = await apiCall('/analytics/predictive');
        const data = await response.json();
        
        if (response.ok) {
            displayPredictiveInsights(data);
        } else {
            console.error('Predictive analytics error:', data);
            showPredictivePlaceholder();
        }
    } catch (error) {
        console.error('Error loading predictive spending:', error);
        showPredictivePlaceholder();
    }
}

function showPredictivePlaceholder() {
    const container = document.getElementById('predictive-insights');
    if (!container) return;
    
    container.innerHTML = `
        <div class="insight-card info">
            <div class="insight-icon">📊</div>
            <div class="insight-content">
                <h4>Building Your Profile</h4>
                <p>Add more transactions to see personalized spending predictions and insights!</p>
            </div>
        </div>
    `;
}

function displayPredictiveInsights(data) {
    const container = document.getElementById('predictive-insights');
    if (!container) {
        console.error('Predictive insights container not found');
        return;
    }
    
    const insights = [];
    
    // Spending prediction
    if (data.predicted_spending && data.predicted_spending > 0) {
        insights.push({
            icon: '📊',
            title: 'Spending Forecast',
            message: `Based on your patterns, you'll likely spend ₹${data.predicted_spending.toLocaleString()} this month.`,
            type: 'info'
        });
    }
    
    // Budget warning
    if (data.budget_warning) {
        insights.push({
            icon: '⚠️',
            title: 'Budget Alert',
            message: data.budget_warning,
            type: 'warning'
        });
    }
    
    // Savings opportunity
    if (data.savings_opportunity && data.savings_opportunity > 0) {
        insights.push({
            icon: '💰',
            title: 'Savings Opportunity',
            message: `You could save ₹${data.savings_opportunity.toLocaleString()} by reducing ${data.top_category} expenses.`,
            type: 'success'
        });
    }
    
    // Unusual spending
    if (data.unusual_spending) {
        insights.push({
            icon: '🔍',
            title: 'Unusual Activity',
            message: `Your ${data.unusual_category} spending is ${data.unusual_percent}% higher than usual.`,
            type: 'warning'
        });
    }
    
    // If no insights, show placeholder
    if (insights.length === 0) {
        showPredictivePlaceholder();
        return;
    }
    
    // Render insights
    container.innerHTML = insights.map(insight => `
        <div class="insight-card ${insight.type}">
            <div class="insight-icon">${insight.icon}</div>
            <div class="insight-content">
                <h4>${insight.title}</h4>
                <p>${insight.message}</p>
            </div>
        </div>
    `).join('');
}

// Enhanced AI message with voice support
const originalSendAIMessage = sendAIMessage;
sendAIMessage = async function() {
    const input = document.getElementById('ai-chat-input');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Add user message to chat
    addAIMessage(message, 'user');
    input.value = '';
    
    // Show typing indicator
    showAITyping();
    
    try {
        const response = await apiCall('/chat/message', {
            method: 'POST',
            body: JSON.stringify({ message })
        });
        
        const data = await response.json();
        
        // Remove typing indicator
        removeAITyping();
        
        if (response.ok) {
            addAIMessage(data.response, 'bot');
            
            // Speak response if voice is enabled
            const voiceEnabled = localStorage.getItem('voiceEnabled') === 'true';
            if (voiceEnabled) {
                speakResponse(data.response);
            }
        } else {
            addAIMessage('Sorry, I encountered an error. Please try again!', 'bot');
        }
    } catch (error) {
        removeAITyping();
        addAIMessage('Sorry, I\'m having trouble connecting. Please check if the backend is running!', 'bot');
        console.error('AI Chat error:', error);
    }
};


function toggleVoiceResponse(enabled) {
    localStorage.setItem('voiceEnabled', enabled);
    if (enabled) {
        showNotification('Voice responses enabled! 🔊', 'success');
    } else {
        showNotification('Voice responses disabled', 'info');
        if (synthesis) {
            synthesis.cancel();
        }
    }
}

// Load voice preference
document.addEventListener('DOMContentLoaded', () => {
    const voiceEnabled = localStorage.getItem('voiceEnabled') === 'true';
    const checkbox = document.getElementById('voice-enabled');
    if (checkbox) {
        checkbox.checked = voiceEnabled;
    }
});

// Update loadDashboard to include predictions
const originalLoadDashboard = loadDashboard;
loadDashboard = async function() {
    updateUserInfo();
    await loadTransactions();
    await loadGoals();
    await loadPredictiveSpending();
};
