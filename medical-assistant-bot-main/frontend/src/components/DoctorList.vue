<template>
    <div class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <div>
                    <h3>Available Doctors</h3>
                    <p class="subtitle">Specialization: {{ specialization }}</p>
                </div>
                <button class="icon-btn" @click="$emit('close')">x</button>
            </div>

            <div class="doctor-list">
                <div
                    v-for="doc in doctors"
                    :key="doc.id"
                    class="doctor-card"
                    >
                    <div class="doctor-main">
                        <p class="doctor-name">{{ doc.name }}</p>
                        <p class="doctor-specialization">{{ doc.specialization }}</p>
                    </div>
                    <div class="doctor-meta">
                        <p class="rating">Rating {{ doc.rating }}/5</p>
                        <button @click="chooseDoctor(doc.id)">
                            Book Appointment
                        </button>
                    </div>
                </div>
            </div>

            <button class="close-btn" @click="$emit('close')">Close</button>

            <SlotModal
                v-if="selectedDoctorId"
                :doctor-id="selectedDoctorId"
                @close="selectedDoctorId = null"
            />
        </div>
    </div>
</template>

<script>
import api from "../services/api";
import SlotModal from "./SlotModal.vue";

export default {
    props: ["specialization"],
    components: { SlotModal },

    data() {
        return {
            doctors: [],
            selectedDoctorId: null,
        };
    },

    async mounted() {
        try {
            const res = await api.get(
                `doctors/?specialization=${this.specialization}`
            );
            this.doctors = res.data;
        } catch (error) {
            console.error("Error fetching doctors:", error);
        }
    },

    methods: {
        chooseDoctor(id) {
            this.selectedDoctorId = id;
        },
    },
};
</script>

<style scoped>
.modal {
    position: fixed;
    inset: 0;
    background: rgba(15, 23, 42, 0.45);
    backdrop-filter: blur(4px);
    z-index: 45;
    padding: 20px;
    box-sizing: border-box;
    display: flex;
    align-items: center;
    justify-content: center;
}

.modal-content {
    background: #ffffff;
    width: min(640px, 92vw);
    border-radius: 18px;
    border: 1px solid #d9e4f2;
    box-shadow: 0 24px 60px rgba(15, 23, 42, 0.22);
    padding: 20px;
    max-height: 88vh;
    display: flex;
    flex-direction: column;
    gap: 12px;
    overflow: hidden;
}

.modal-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 12px;
}

.modal-header h3 {
    margin: 0;
    color: #0f172a;
}

.subtitle {
    margin: 5px 0 0;
    color: #64748b;
    text-transform: capitalize;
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

.doctor-list {
    overflow-y: auto;
    flex: 1;
    min-height: 0;
    padding-right: 4px;
}

.doctor-card {
    border: 1px solid #dce7f5;
    border-radius: 14px;
    padding: 12px;
    margin-bottom: 10px;
    display: flex;
    justify-content: space-between;
    gap: 12px;
    align-items: center;
    background: linear-gradient(180deg, #ffffff, #f8fbff);
}

.doctor-name {
    margin: 0;
    font-weight: 700;
    color: #0f172a;
}

.doctor-specialization,
.rating {
    margin: 4px 0 0;
    color: #475569;
    text-transform: capitalize;
}

.doctor-meta {
    text-align: right;
}

.doctor-meta button,
.close-btn {
    border: none;
    border-radius: 11px;
    padding: 9px 12px;
    background: linear-gradient(135deg, #0ea5e9, #14b8a6);
    color: #fff;
    font-weight: 700;
    cursor: pointer;
}

.close-btn {
    align-self: flex-end;
    background: #0f172a;
}

@media (max-width: 640px) {
    .doctor-card {
        flex-direction: column;
        align-items: flex-start;
    }

    .doctor-meta {
        width: 100%;
        text-align: left;
    }
}
</style>
