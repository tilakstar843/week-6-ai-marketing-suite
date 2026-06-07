document.addEventListener('DOMContentLoaded', () => {
    // State management
    let brandBibleText = '';
    let generatedContent = null;
    let businessProfile = null;
    let activeSectionId = null;

    // Elements
    const navItems = document.querySelectorAll('.nav-item');
    const panels = document.querySelectorAll('.panel');
    const geminiKeyInput = document.getElementById('gemini-key');
    const btnExportDocx = document.getElementById('btn-export-docx');
    
    // Brand Bible elements
    const bibleLoader = document.getElementById('bible-loader');
    const bibleTextDiv = document.getElementById('bible-text');
    const bibleMenu = document.getElementById('bible-sections-menu');

    // Telegram Bot elements
    const telegramChatLog = document.getElementById('telegram-chat-log');
    const telegramInput = document.getElementById('telegram-chat-input');
    const btnTelegramSend = document.getElementById('btn-telegram-send');

    // n8n elements
    const btnRunN8n = document.getElementById('btn-run-n8n');
    const sheetTableBody = document.querySelector('#sheet-preview-table tbody');
    const nodes = {
        trigger: document.getElementById('node-trigger'),
        cmo: document.getElementById('node-cmo'),
        sanitize: document.getElementById('node-sanitize'),
        sheet: document.getElementById('node-sheet')
    };

    // Storefront Redirects
    const telegramRedirectButtons = document.querySelectorAll('.btn-telegram-redirect');

    // Init API key from local storage if exists
    if (localStorage.getItem('gemini_api_key')) {
        geminiKeyInput.value = localStorage.getItem('gemini_api_key');
    }

    geminiKeyInput.addEventListener('change', (e) => {
        localStorage.setItem('gemini_api_key', e.target.value);
        showToast('API Key saved locally', 'info');
    });

    // --- Tab Switching Logic ---
    navItems.forEach(item => {
        item.addEventListener('click', () => {
            const targetTab = item.getAttribute('data-tab');
            
            navItems.forEach(nav => nav.classList.remove('active'));
            panels.forEach(p => p.classList.remove('active'));

            item.classList.add('active');
            document.getElementById(`panel-${targetTab}`).classList.add('active');
        });
    });

    // --- Toast Notification Helper ---
    function showToast(message, type = 'success') {
        const container = document.getElementById('toast-container');
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        
        let icon = 'fa-circle-check';
        if (type === 'error') icon = 'fa-triangle-exclamation';
        if (type === 'info') icon = 'fa-circle-info';
        
        toast.innerHTML = `
            <i class="fa-solid ${icon}"></i>
            <span>${message}</span>
        `;
        container.appendChild(toast);

        setTimeout(() => {
            toast.style.animation = 'slideIn 0.3s reverse forwards';
            setTimeout(() => toast.remove(), 300);
        }, 3000);
    }

    // --- Fetch Business Profile & Brand Bible ---
    async function loadInitialData() {
        try {
            // Get profile details
            const profileRes = await fetch('/api/profile');
            businessProfile = await profileRes.json();
            
            // Generate Brand Bible
            const api_key = geminiKeyInput.value.trim() || null;
            const bibleRes = await fetch('/api/generate-bible', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ api_key })
            });
            const bibleData = await bibleRes.json();
            
            if (bibleData.success) {
                brandBibleText = bibleData.bible;
                renderBrandBible(brandBibleText);
            } else {
                showToast('Failed to generate Brand Bible', 'error');
            }
        } catch (err) {
            console.error(err);
            showToast('Connection to backend failed', 'error');
        }
    }

    // --- Simple Markdown Parser for Brand Bible Render ---
    function renderBrandBible(markdown) {
        bibleLoader.style.display = 'none';
        
        // Split markdown into headings to render menu
        const lines = markdown.split('\n');
        let htmlContent = '';
        const sections = [];
        let curSectionId = null;

        lines.forEach(line => {
            const trimmed = line.trim();
            if (!trimmed) return;

            if (trimmed.startsWith('## ')) {
                const headerText = trimmed.replace('## ', '');
                const cleanId = 'sec-' + headerText.toLowerCase().replace(/[^a-z0-9]+/g, '-');
                sections.push({ id: cleanId, text: headerText });
                curSectionId = cleanId;
                htmlContent += `<h2 id="${cleanId}">${headerText}</h2>`;
            } else if (trimmed.startsWith('# ')) {
                const headerText = trimmed.replace('# ', '');
                htmlContent += `<h1>${headerText}</h1>`;
            } else if (trimmed.startsWith('* ') || trimmed.startsWith('- ')) {
                let liContent = trimmed.substring(2);
                // Simple bold parsing
                liContent = liContent.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
                htmlContent += `<ul><li>${liContent}</li></ul>`;
            } else {
                let pContent = trimmed;
                pContent = pContent.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
                htmlContent += `<p>${pContent}</p>`;
            }
        });

        bibleTextDiv.innerHTML = htmlContent;

        // Render Sidebar Menu
        bibleMenu.innerHTML = '';
        sections.forEach((sec, idx) => {
            const li = document.createElement('li');
            if (idx === 0) li.className = 'active';
            li.innerHTML = `<button data-target="${sec.id}">${sec.text}</button>`;
            bibleMenu.appendChild(li);

            li.querySelector('button').addEventListener('click', (e) => {
                e.preventDefault();
                document.querySelectorAll('#bible-sections-menu li').forEach(el => el.classList.remove('active'));
                li.classList.add('active');
                
                const targetEl = document.getElementById(sec.id);
                if (targetEl) {
                    targetEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            });
        });
    }

    // --- Docx Exporter Trigger ---
    btnExportDocx.addEventListener('click', async () => {
        btnExportDocx.disabled = true;
        const btnText = btnExportDocx.querySelector('span');
        const originalText = btnText.textContent;
        btnText.textContent = 'Generating...';
        showToast('Assembling Word Document...', 'info');

        try {
            const api_key = geminiKeyInput.value.trim() || null;
            const res = await fetch('/api/download-docx', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ api_key })
            });

            if (res.ok) {
                const blob = await res.blob();
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = 'AI_Creators_Arena_Week_6_Submission.docx';
                document.body.appendChild(a);
                a.click();
                a.remove();
                showToast('Word Document downloaded successfully!');
            } else {
                showToast('Failed to download document', 'error');
            }
        } catch (err) {
            console.error(err);
            showToast('Exporter error', 'error');
        } finally {
            btnExportDocx.disabled = false;
            btnText.textContent = originalText;
        }
    });

    // --- Telegram Order Button Redirects ---
    telegramRedirectButtons.forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            // Switch to Telegram tab in dashboard to show user how the bot works!
            const navTelegram = document.querySelector('[data-tab="telegram-bot"]');
            if (navTelegram) navTelegram.click();
            
            // Seed a starter message from customer
            appendChatMessage('Starter Pack requested.', 'outgoing');
            showToast('Navigated to Telegram Assistant', 'info');
            
            setTimeout(() => {
                botReply("Hi! I see you want to order our Starter Pack (3x100g samples at ₹599). Excellent choice for taste decoding! Let's get you set up. Click the checkout button below to message our sales desk directly on WhatsApp.");
                addBotButtons([
                    { text: "Confirm via WhatsApp", action: "whatsapp_redirect" },
                    { text: "View other options", action: "catalog" }
                ]);
            }, 1000);
        });
    });

    // --- Telegram Bot Chat Simulator ---
    function appendChatMessage(text, direction = 'incoming') {
        const msgDiv = document.createElement('div');
        msgDiv.className = `message ${direction}`;
        msgDiv.textContent = text;
        telegramChatLog.appendChild(msgDiv);
        telegramChatLog.scrollTop = telegramChatLog.scrollHeight;
    }

    function botReply(text) {
        appendChatMessage(text, 'incoming');
    }

    function addBotButtons(buttons) {
        const btnContainer = document.createElement('div');
        btnContainer.className = 'chat-btn-group';
        
        buttons.forEach(b => {
            const btn = document.createElement('button');
            btn.className = 'chat-btn';
            btn.textContent = b.text;
            btn.addEventListener('click', () => {
                appendChatMessage(b.text, 'outgoing');
                btnContainer.remove();
                
                setTimeout(() => {
                    handleBotAction(b.action);
                }, 800);
            });
            btnContainer.appendChild(btn);
        });
        
        telegramChatLog.appendChild(btnContainer);
        telegramChatLog.scrollTop = telegramChatLog.scrollHeight;
    }

    function handleBotAction(action) {
        if (action === 'whatsapp_redirect') {
            botReply("Redirecting you to WhatsApp to place your order...");
            setTimeout(() => {
                const wa_url = `https://wa.me/${businessProfile.whatsapp_number}?text=Hi%20AeroBeans!%20I'd%20like%20to%20place%20an%20order%20for%20the%20coffee%20Starter%20Pack.`;
                window.open(wa_url, '_blank');
            }, 500);
        } else if (action === 'catalog') {
            botReply("Here are our subscription options:\n\n1. Starter Pack: ₹599\n2. Explorer Subscription: ₹1,199/mo\n3. Master Roaster Box: ₹2,499");
            addBotButtons([
                { text: "Order Explorer Subscription", action: "order_explorer" },
                { text: "Back to Start", action: "start_flow" }
            ]);
        } else if (action === 'order_explorer') {
            botReply("Great choice! The Explorer Subscription delivers 2x250g premium single-origin bags monthly. Let's finish your setup on WhatsApp.");
            addBotButtons([
                { text: "Open WhatsApp Checkout", action: "whatsapp_redirect" }
            ]);
        } else if (action === 'start_flow') {
            triggerStartFlow();
        }
    }

    function triggerStartFlow() {
        botReply("Welcome to AeroBeans Coffee Assistant! ☕\n\nI am your AI Business Assistant. I help you choose, order, and customize your freshly roasted specialty coffee subscriptions. How can I help you today?");
        addBotButtons([
            { text: "Take Coffee Taste Quiz", action: "catalog" },
            { text: "Order Starter Pack (₹599)", action: "whatsapp_redirect" }
        ]);
    }

    // Send chat text input
    function handleChatSend() {
        const text = telegramInput.value.trim();
        if (!text) return;
        
        appendChatMessage(text, 'outgoing');
        telegramInput.value = '';

        setTimeout(() => {
            const lowerText = text.toLowerCase();
            if (lowerText.includes('start') || lowerText.includes('hello') || lowerText.includes('hi')) {
                triggerStartFlow();
            } else if (lowerText.includes('order') || lowerText.includes('buy') || lowerText.includes('price')) {
                botReply("Would you like to check out our options or go straight to ordering?");
                addBotButtons([
                    { text: "Browse Coffee Catalog", action: "catalog" },
                    { text: "Check out on WhatsApp", action: "whatsapp_redirect" }
                ]);
            } else {
                botReply("I've logged your request. For ordering details, deliveries, or direct queries, you can connect directly with our representatives on WhatsApp.");
                addBotButtons([
                    { text: "Chat on WhatsApp", action: "whatsapp_redirect" }
                ]);
            }
        }, 1000);
    }

    btnTelegramSend.addEventListener('click', handleChatSend);
    telegramInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') handleChatSend();
    });

    // Initialize bot message
    setTimeout(() => {
        botReply("Hi! I'm the AeroBeans bot. Type /start or click below to explore our specialty roasted coffee.");
        addBotButtons([
            { text: "/start", action: "start_flow" }
        ]);
    }, 1500);

    // --- n8n Automation Work Flow Simulator ---
    btnRunN8n.addEventListener('click', async () => {
        btnRunN8n.disabled = true;
        showToast('Triggering n8n Workflow...', 'info');

        // Clear active nodes
        Object.values(nodes).forEach(n => n.classList.remove('active-node', 'success-node'));

        // Node 1: Trigger
        nodes.trigger.classList.add('active-node');
        await sleep(1000);
        nodes.trigger.classList.remove('active-node');
        nodes.trigger.classList.add('success-node');

        // Node 2: AI CMO
        nodes.cmo.classList.add('active-node');
        showToast('Running AI CMO Content Pack Generator...', 'info');
        
        let contentData = null;
        try {
            const api_key = geminiKeyInput.value.trim() || null;
            const res = await fetch('/api/generate-content', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ api_key })
            });
            const data = await res.json();
            if (data.success) {
                contentData = data.content;
            }
        } catch (err) {
            console.error(err);
        }

        await sleep(1800);
        nodes.cmo.classList.remove('active-node');
        nodes.cmo.classList.add('success-node');

        // Node 3: Sanitize JSON
        nodes.sanitize.classList.add('active-node');
        await sleep(1000);
        nodes.sanitize.classList.remove('active-node');
        nodes.sanitize.classList.add('success-node');

        // Node 4: Log Google Sheets
        nodes.sheet.classList.add('active-node');
        await sleep(1000);
        nodes.sheet.classList.remove('active-node');
        nodes.sheet.classList.add('success-node');

        if (contentData) {
            // Append generated row to mock table
            sheetTableBody.innerHTML = ''; // Clear empty message
            const row = document.createElement('tr');
            
            const timestamp = new Date().toLocaleString();
            row.innerHTML = `
                <td>${timestamp}</td>
                <td><strong style="color:#2d6a4f">${contentData.keyword}</strong></td>
                <td>${contentData.blog_title}</td>
                <td><code>${contentData.meta_title}</code></td>
                <td><code>${contentData.meta_description}</code></td>
                <td title="${contentData.instagram_caption}">${contentData.instagram_caption}</td>
                <td title="${contentData.linkedin_post}">${contentData.linkedin_post}</td>
            `;
            sheetTableBody.appendChild(row);
            showToast('Workflow successfully completed! Google Sheet updated.');
        } else {
            showToast('Workflow completed, but failed to retrieve new content data.', 'error');
        }

        btnRunN8n.disabled = false;
    });

    function sleep(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }

    // Load initial data
    loadInitialData();
});
