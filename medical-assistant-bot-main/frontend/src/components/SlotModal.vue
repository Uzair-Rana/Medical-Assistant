<template>
    <div class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h3>Available Slots</h3>
                <button class="icon-btn" @click="$emit('close')">x</button>
            </div>
            <div class="slots-list">
                <div
                    v-for="slot in slots"
                    :key="slot.id"
                    class="slot-card"
                    >
                    <span>{{ slot.date }} - {{ slot.time }}</span>
                    <button @click="book(slot.id)">Book</button>
                </div>
            </div>
            <p
                v-if="statusMessage"
                :class="['status-msg', statusType === 'success' ? 'is-success' : 'is-error']"
            >
                {{ statusMessage }}
            </p>
            <button class="close-btn" @click="$emit('close')">Close</button>
        </div>
    </div>
</template>

<script>
import api from "../services/api.js";

export default {
    props: ["doctorId"],

    data() {
        return {
            slots: [],
            statusMessage: "",
            statusType: "success",
        };
    },

    async mounted() {
        await this.loadSlots();
    },

    methods: {
        async loadSlots() {
            const res = await api.get(`doctors/${this.doctorId}/slots/`);
            this.slots = res.data;
        },

        async book(slotId) {
            this.statusMessage = "";
            try {
                const res = await api.post("appointments/book/", {
                    slot_id: slotId,
                });

                this.statusType = "success";
                this.statusMessage = res.data.message || "Appointment booked successfully!";
                setTimeout(() => {
                    this.$emit("close");
                }, 1200);
            } catch (error) {
                if (error.response?.status === 409) {
                    this.statusType = "error";
                    this.statusMessage = "This slot is already booked. Please choose another slot.";
                    await this.loadSlots();
                    return;
                }

                if (error.response?.status === 401) {
                    this.statusType = "error";
                    this.statusMessage = "Please log in before booking an appointment.";
                    return;
                }

                this.statusType = "error";
                this.statusMessage = "Unable to book this slot right now. Please try again.";
            }
        },
    },
};
</script>

<style scoped>
.modal {
    position: fixed;
    inset: 0;
    background: rgba(15, 23, 42, 0.4);
    backdrop-filter: blur(4px);
    z-index: 60;
    padding: 20px;
    box-sizing: border-box;
    display: flex;
    align-items: center;
    justify-content: center;
}

.modal-content {
    width: min(560px, 92vw);
    background: #ffffff;
    border: 1px solid #dbe6f3;
    border-radius: 18px;
    box-shadow: 0 24px 60px rgba(15, 23, 42, 0.2);
    max-height: 86vh;
    padding: 18px;
    display: flex;
    flex-direction: column;
    overflow: hidden;
    gap: 12px;
}

.modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.modal-header h3 {
    margin: 0;
    color: #0f172a;
}

.icon-btn {
    border: 1px solid #d4deea;
    background: #f8fafc;
    border-radius: 9px;
    width: 32px;
    height: 32px;
    cursor: pointer;
    font-weight: 700;
    color: #334155;
}

.slots-list {
    overflow-y: auto;
    flex: 1;
    min-height: 0;
    margin-bottom: 10px;
    padding-right: 4px;
}

.slot-card {
    border: 1px solid #dce7f5;
    border-radius: 12px;
    padding: 10px 11px;
    margin-bottom: 8px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    background: linear-gradient(180deg, #ffffff, #f8fbff);
}

.slot-card button,
.close-btn {
    border: none;
    border-radius: 11px;
    padding: 8px 12px;
    background: linear-gradient(135deg, #0ea5e9, #14b8a6);
    color: #fff;
    font-weight: 700;
    cursor: pointer;
}

.close-btn {
    align-self: flex-end;
    background: #0f172a;
}

.status-msg {
    margin: 0;
    padding: 10px 12px;
    border-radius: 10px;
    font-size: 0.9rem;
    font-weight: 600;
}

.status-msg.is-success {
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    color: #047857;
}

.status-msg.is-error {
    background: #fff1f2;
    border: 1px solid #fecdd3;
    color: #be123c;
}

@media (max-width: 640px) {
    .slot-card {
        flex-direction: column;
        align-items: flex-start;
    }
}
</style>
