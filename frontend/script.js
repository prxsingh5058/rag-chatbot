const API_URL = "http://127.0.0.1:8000/chat";

const chatButton = document.getElementById("chat-button");
const chatWindow = document.getElementById("chat-window");
const chatMessages = document.getElementById("chat-messages");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");

let chatHistory = [];

/* OPEN CHAT */
chatButton.addEventListener("click", () => {

    const isOpen = chatWindow.classList.contains("open");

    chatWindow.classList.toggle("open");

    if (!isOpen && chatMessages.children.length === 0) {
        addBotMessage(`
<p>Hello! 👋</p>

<p>Welcome to <strong>Strengths Masters</strong>.</p>

<p>How can I help you today?</p>

<button class="suggest-btn" onclick="handleQuickAction('students')">🎓 Students</button>
<button class="suggest-btn" onclick="handleQuickAction('org')">🏢 Organisations</button>
<button class="suggest-btn" onclick="handleInsights()">💡 Insights</button>
<button class="suggest-btn" onclick="handleQuickAction('contact')">📩 Contact</button>
<button class="suggest-btn" onclick="handleQuickAction('policies')">📄 Policies</button>
`);
    }

     if (!isOpen) {
        userInput.focus();
    }

});

/* =========================
   TYPING INDICATOR
========================= */

function showTypingIndicator() {
    const div = document.createElement("div");
    div.className = "bot-message typing";
    div.id = "typing-indicator";

    div.innerHTML = `
        <span></span><span></span><span></span>
    `;

    chatMessages.appendChild(div);

    chatMessages.scrollTo({
        top: chatMessages.scrollHeight,
        behavior: "smooth"
    });
}

function removeTypingIndicator() {
    const el = document.getElementById("typing-indicator");
    if (el) el.remove();
}

/* QUICK ACTIONS */
function handleQuickAction(type){

    const data = {
        students: {
            msg: "I want student information.",
            reply: "🎓 **Programs for Students**\n\nStrengths Masters helps students understand their unique strengths, build confidence, and develop the skills needed for academic success, career readiness, and personal growth.\n\nOur student-focused programs combine strengths discovery, behavioural insights, and practical development activities to help students unlock their potential.\n\nExplore our Programs for Students:",
            link: "https://www.strengthsmasters.com/strengths-for-students/"
        },

        org: {
            msg: "I want organisational solutions.",
            reply: "🏢 **Solutions for Organisations**\n\nStrengths Masters partners with organisations to develop stronger leaders, improve team effectiveness, and create high-performing workplace cultures.\n\nOur programs support managers, emerging leaders, and professionals through strengths-based learning, workshops, assessments, and leadership development experiences.\n\nExplore our Organisational Solutions:",
            link: "https://www.strengthsmasters.com/strengths-for-organisations/"
        },

        contact: {
            msg: "I want to contact support.",
            reply: "📩 **Connect with Strengths Masters**\n\nOur team would be happy to help you with program details, consultations, partnerships, or any questions you may have.\n\nContact us through our official email: neelam@strengthsmasters.com\n\n**Book a Call**\n\nYou can reach out to us or schedule a conversation through our contact page:\n\nExplore Contact Information:",
            link: "https://www.strengthsmasters.com/contact-us/"
        },
        policies: {
            msg: "Show policies.",
            reply: "Policy details will be shared soon."
        }
    };

    const item = data[type];

    addUserMessage(item.msg);

    showTypingIndicator();

    setTimeout(() => {
        removeTypingIndicator();

        let text = item.reply;

        if(item.link){
            let linkText = "Learn More →";

            if(type === "students"){
                linkText = "Explore Page for Students →";
            }
            else if(type === "org"){
                linkText = "Explore Organisational Solutions →";
            }
            else if(type === "contact"){
                linkText = "Visit Contact Page →";
            }

            text += `<br><br><a href="${item.link}" target="_blank">${linkText}</a>`;
        }

        addBotMessage(text);

    }, 800);
}

/* INSIGHTS */
function handleInsights(){

    addUserMessage("I want insights");

    showTypingIndicator();

    setTimeout(() => {
        removeTypingIndicator();

        addBotMessage(`
            <b>💡 Insights & Resources</b><br><br>

            Explore Strengths Masters' latest resources, research, and learning materials to discover insights on strengths, leadership, behavioural science, and personal development.<br><br>

            <button class="sub-btn" onclick="openInsight('case')">📚 Case Studies</button>
            <button class="sub-btn" onclick="openInsight('blog')">✍️ Blogs</button>
            <button class="sub-btn" onclick="openInsight('mag')">📰 Magazine</button>
            <button class="sub-btn" onclick="openInsight('report')">📄 Ungraded Report</button>
        `);
         }, 800);

}

/* INSIGHT ROUTES */
function openInsight(type){

    const map = {
        case: { label: "Case Studies", url: "https://www.strengthsmasters.com/case-studies/" },
        blog: { label: "Blog", url: "https://www.strengthsmasters.com/blog/" },
        mag: { label: "Magazine", url: "https://www.strengthsmasters.com/vibe-and-hustle/" },
        report: { label: "Ungraded Report", url: "https://www.strengthsmasters.com/ungraded/" }
    };

    const item = map[type];

    addUserMessage(item.label);

    showTypingIndicator();

    setTimeout(() => {
        removeTypingIndicator();

        addBotMessage(`**${item.label}**<br><br>You can explore this resource here:<br><br><a href="${item.url}" target="_blank">View ${item.label} →</a>`);
    }, 800);
}

/* USER MESSAGE */
function addUserMessage(text){

    chatHistory.push({ role: "user", text });

    const div = document.createElement("div");
    div.className = "user-message";
    div.textContent = text;

    chatMessages.appendChild(div);

    chatMessages.scrollTo({
        top: chatMessages.scrollHeight,
        behavior: "smooth"
    });
}

/* BOT MESSAGE */
function addBotMessage(text){

    chatHistory.push({ role: "bot", text });

    const div = document.createElement("div");
    div.className = "bot-message";

    if (text.includes("<button")) {
        div.innerHTML = text;
    } else {
        div.innerHTML = marked.parse(text);
    }

    chatMessages.appendChild(div);

    chatMessages.scrollTo({
        top: chatMessages.scrollHeight,
        behavior: "smooth"
    });
}

/* SEND MESSAGE */
async function sendMessage(){

    const text = userInput.value.trim();
    if (!text) return;

    addUserMessage(text);

    userInput.value = "";
    sendBtn.disabled = true;
    userInput.disabled = true;

    showTypingIndicator();

    try {

        const res = await fetch(API_URL, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question: text })
        });

        const data = await res.json();

        removeTypingIndicator();
        addBotMessage(data.answer);

    } catch (e) {
        removeTypingIndicator();
        addBotMessage("Error connecting to server.");
    }

    sendBtn.disabled = false;
    userInput.disabled = false;
}

sendBtn.addEventListener("click", sendMessage);

userInput.addEventListener("keypress", (e) => {
    if (e.key === "Enter") sendMessage();
});