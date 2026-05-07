<template>
    <div class="chat-shell">
        <div class="chat-card">
            <div class="chat-header">
                <div>
                    <h2>Medical Assistant</h2>
                    <p>Describe your symptoms and get quick guidance.</p>
                </div>
                <span class="status-badge">Online</span>
            </div>

            <div class="chat-box">
                <div
                    v-for="(msg, index) in messages"
                    :key="index"
                    :class="[
                        'msg-row',
                        msg.sender === 'user' ? 'is-user' : 'is-bot',
                    ]"
                >
                    <div class="msg-bubble">
                        {{ msg.text }}
                    </div>
                </div>
            </div>

            <div class="input-area">
                <input
                    v-model="input"
                    @keyup.enter="sendMessage"
                    placeholder="Type your symptoms..."
                />
                <button @click="sendMessage">Send</button>
            </div>

            <div v-if="showDoctorsButton" class="cta-row">
                <button class="doctors-btn" @click="openDoctors">
                    View Available Doctors
                </button>
            </div>
        </div>

        <DoctorList
            v-if="showDoctors"
            :specialization="specialization"
            @close="showDoctors = false"
        />
    </div>
</template>

<script>
import api from "../services/api.js";
import DoctorList from "./DoctorList.vue";

export default {
    components: { DoctorList },

    data() {
        return {
            input: "",
            messages: [
                {
                    sender: "bot",
                    text: "Hi, I am your friendly health assistant. I am here to help. Please tell me your symptoms.",
                },
            ],
            showDoctorsButton: false,
            showDoctors: false,
            specialization: "general",
        };
    },

    methods: {
        async sendMessage() {
            if (!this.input) return;

            // Add user message to chat
            this.messages.push({ sender: "user", text: this.input });

            try {
                // Send free-text input to backend
                const res = await api.post("chat/analyze/", {
                    symptoms_text: this.input
                });

                if (res.data.disease) {
                    this.messages.push({
                        sender: "bot",
                        text: `You may have ${res.data.disease} (confidence: ${res.data.confidence})`,
                    });

                    this.specialization = res.data.specialization || "general";
                    this.showDoctorsButton = true;
                } else {
                    this.messages.push({
                        sender: "bot",
                        text: res.data.message || "No disease detected.",
                    });
                }
            } catch (error) {
                console.error(error);
                this.messages.push({
                    sender: "bot",
                    text: "Server error. Please try again.",
                });
            }

            // Clear input
            this.input = "";
        },

        openDoctors() {
            this.showDoctors = true;
        },
    },
};
</script>

<style scoped>
.chat-shell {
    min-height: 100vh;
    padding: 16px 16px;
    margin: -10px;
    background:
        radial-gradient(circle at 20% 20%, rgba(14, 165, 233, 0.16), transparent 35%),
        radial-gradient(circle at 80% 0%, rgba(16, 185, 129, 0.14), transparent 30%),
        linear-gradient(160deg, #f8fbff 0%, #edf7f2 100%);
    display: flex;
    justify-content: center;
}

.chat-card {
    width: min(760px, 100%);
    background: rgba(255, 255, 255, 0.88);
    border: 1px solid rgba(148, 163, 184, 0.35);
    box-shadow: 0 24px 60px rgba(15, 23, 42, 0.14);
    border-radius: 22px;
    padding: 20px;
    backdrop-filter: blur(7px);
}

.chat-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 14px;
}

.chat-header h2 {
    margin: 0;
    font-family: "Segoe UI Semibold", "Trebuchet MS", sans-serif;
    font-size: 1.35rem;
    color: #0f172a;
}

.chat-header p {
    margin: 6px 0 0;
    color: #475569;
    font-size: 0.92rem;
}

.status-badge {
    background: #ecfdf5;
    color: #047857;
    border: 1px solid #a7f3d0;
    border-radius: 999px;
    padding: 6px 11px;
    font-size: 0.78rem;
    font-weight: 700;
}

.chat-box {
    background: #f8fafc;
    border: 1px solid #dbe7f5;
    border-radius: 16px;
    padding: 14px;
    height: min(58vh, 460px);
    overflow-y: auto;
    box-shadow: inset 0 1px 2px rgba(15, 23, 42, 0.05);
}

.msg-row {
    display: flex;
    margin-bottom: 10px;
}

.msg-row.is-user {
    justify-content: flex-end;
}

.msg-row.is-bot {
    justify-content: flex-start;
}

.msg-bubble {
    max-width: 82%;
    padding: 10px 12px;
    border-radius: 14px;
    line-height: 1.45;
    font-size: 0.95rem;
    white-space: pre-wrap;
}

.is-user .msg-bubble {
    background: linear-gradient(135deg, #0ea5e9, #0284c7);
    color: #fff;
    border-bottom-right-radius: 5px;
}

.is-bot .msg-bubble {
    background: #ffffff;
    color: #1f2937;
    border: 1px solid #d8e3f0;
    border-bottom-left-radius: 5px;
}

.input-area {
    display: flex;
    gap: 10px;
    margin-top: 14px;
}

.input-area input {
    flex: 1;
    border: 1px solid #c7d7ea;
    border-radius: 12px;
    padding: 11px 12px;
    font-size: 0.95rem;
    background: #fff;
    outline: none;
}

.input-area input:focus {
    border-color: #38bdf8;
    box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.2);
}

.input-area button,
.doctors-btn {
    border: none;
    border-radius: 12px;
    padding: 10px 14px;
    background: linear-gradient(135deg, #0ea5e9, #14b8a6);
    color: #fff;
    font-weight: 700;
    cursor: pointer;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.input-area button:hover,
.doctors-btn:hover {
    transform: translateY(-1px);
    box-shadow: 0 9px 16px rgba(14, 165, 233, 0.28);
}

.cta-row {
    margin-top: 14px;
}
</style>
