import axios from 'axios';

const api = axios.create({
  baseURL: '/api/v1',
  headers: { 'Content-Type': 'application/json' },
});

// ── Ideas ────────────────────────────────────────────────────

export const ideasApi = {
  list: (params?: { status?: string; category?: string }) =>
    api.get('/ideas', { params }),

  create: (data: { raw_text: string; auto_expand?: boolean; tags?: string[] }) =>
    api.post('/ideas', data),

  generateScripts: (ideaId: number, platforms?: string[]) =>
    api.post(`/ideas/${ideaId}/generate-scripts`, null, {
      params: { platforms: platforms || ['instagram', 'tiktok', 'linkedin'] },
    }),
};

// ── Scripts ──────────────────────────────────────────────────

export const scriptsApi = {
  list: (params?: { status?: string; platform?: string }) =>
    api.get('/scripts', { params }),

  get: (id: number) => api.get(`/scripts/${id}`),

  update: (id: number, data: Record<string, any>) =>
    api.patch(`/scripts/${id}`, data),

  schedule: (id: number, scheduledFor: string) =>
    api.post(`/scripts/${id}/schedule`, null, {
      params: { scheduled_for: scheduledFor },
    }),
};

// ── Repurpose ────────────────────────────────────────────────

export const repurposeApi = {
  list: () => api.get('/repurpose'),

  create: (data: { url: string; auto_generate_scripts?: boolean }) =>
    api.post('/repurpose', data),
};

// ── Trending ─────────────────────────────────────────────────

export const trendingApi = {
  get: () => api.get('/trending'),
  search: (query: string) => api.get('/trending/search', { params: { query } }),
};

// ── Brand Voice ──────────────────────────────────────────────

export const brandVoiceApi = {
  get: () => api.get('/brand-voice'),
  update: (data: Record<string, any>) => api.put('/brand-voice', data),
};

export default api;
