import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const apiClient = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

export const apiService = {
    // Predictions
    predict: (text) => apiClient.post('/predict', { text }),
    predictBatch: (texts) => apiClient.post('/predict/batch', { texts }),

    // Categories
    getCategories: () => apiClient.get('/categories'),

    // Monitoring
    getDashboardData: () => apiClient.get('/monitoring/dashboard-data'),
    getRecentPredictions: (limit = 100, offset = 0) =>
        apiClient.get(`/monitoring/predictions?limit=${limit}&offset=${offset}`),
    getDriftReport: () => apiClient.get('/monitoring/drift'),
    getABTestResults: () => apiClient.get('/monitoring/ab-test/results'),
    logGroundTruth: (predictionId, trueLabel) =>
        apiClient.post('/monitoring/log', { prediction_id: predictionId, true_label: trueLabel }),

    // Health
    getHealth: () => apiClient.get('/health'),
    getModelInfo: () => apiClient.get('/model/info'),
};

export default apiClient;
