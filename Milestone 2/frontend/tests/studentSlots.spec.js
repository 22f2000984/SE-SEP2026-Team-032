/* A student's data includes the weekly slots of the proposed mentor, so the My mentor page can show them. */
import { describe, it, expect, beforeEach, vi } from 'vitest';

const MENTOR = { mentor_id: 4, user_id: 12, full_name: 'Dr. Meera Iyer', qualifications: 'PhD', experience_years: 12, bio: 'Data mentor', skills_text: 'SQL', profile_status: 'verified', max_students: 3, topics: ['Data Science'], availability: [{ slot_id: 7, day_of_week: 'Saturday', start_time: '18:00', end_time: '20:00' }, { slot_id: 8, day_of_week: 'Sunday', start_time: '10:00', end_time: '11:00' }] };
const ANSWERS = {
  'POST /api/auth/login': { token: 'T', user: { id: 11, email: 'asha@ds.study.iitm.ac.in', full_name: 'Asha Verma', role: 'student' } },
  'GET /api/students/me': { profile: { student_id: 1, user_id: 11, full_name: 'Asha Verma', email: 'asha@ds.study.iitm.ac.in', topics: ['Data Science'], looking_for_mentor: true } },
  'GET /api/matches/me': { matches: [{ match_id: 5, student_id: 1, mentor_id: 4, status: 'proposed', mentor_response: 'pending', student_response: 'pending', match_score: 90, score_reasons: '', notes: '', proposed_at: '2026-11-20T10:00:00', log: [], other: MENTOR }] },
  'GET /api/notifications': { notifications: [] },
  'GET /api/feedback/me': { feedback: [] },
  'GET /api/concerns/me': { concerns: [] },
  'GET /api/checkins/me': { checkins: [] }
};

beforeEach(() => {
  vi.resetModules();
  vi.stubEnv('VITE_API_URL', 'http://api.test/');
  vi.stubGlobal('fetch', async (url, options) => {
    const body = ANSWERS[`${options.method} ${url.replace('http://api.test', '')}`];
    if (!body) return { ok: false, status: 404, json: async () => ({ error: 'Not found.' }) };
    return { ok: true, status: 200, json: async () => body };
  });
});

describe('student sees the mentor slots', () => {
  it('copies the slots of the proposed mentor into db', async () => {
    const remote = await import('../src/services/remote');
    const { db } = await import('../src/services/db');
    await remote.login('asha@ds.study.iitm.ac.in', 'demo123');
    expect(db.slots).toEqual([
      { id: 7, mentorId: 12, day: 'Saturday', start: '18:00', end: '20:00' },
      { id: 8, mentorId: 12, day: 'Sunday', start: '10:00', end: '11:00' }
    ]);
  });
});
