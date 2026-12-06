/* The "Working..." indicator: it is on while a call to the server runs, and off again after success AND after an error. */
import { describe, it, expect, beforeEach, vi } from 'vitest';

let finishCall;
beforeEach(() => {
  vi.resetModules();
  vi.stubEnv('VITE_API_URL', 'http://api.test/');
});

async function loadModules() {
  const { api } = await import('../src/services/api');
  const { isBusy } = await import('../src/composables/useBusy');
  return { api, isBusy };
}

describe('busy indicator', () => {
  it('is busy while the server works and idle afterwards', async () => {
    vi.stubGlobal('fetch', () => new Promise(resolve => { finishCall = () => resolve({ ok: true, status: 200, json: async () => ({ done: true }) }); }));
    const { api, isBusy } = await loadModules();
    expect(isBusy.value).toBe(false);
    const call = api('POST', '/api/x', {});
    expect(isBusy.value).toBe(true);
    finishCall();
    await call;
    expect(isBusy.value).toBe(false);
  });

  it('is idle again after a server error', async () => {
    vi.stubGlobal('fetch', async () => ({ ok: false, status: 409, json: async () => ({ error: 'Nope.' }) }));
    const { api, isBusy } = await loadModules();
    await expect(api('POST', '/api/x', {})).rejects.toThrow('Nope.');
    expect(isBusy.value).toBe(false);
  });

  it('is idle again when the server cannot be reached', async () => {
    vi.stubGlobal('fetch', async () => { throw new Error('offline'); });
    const { api, isBusy } = await loadModules();
    await expect(api('GET', '/api/x')).rejects.toThrow(/Cannot reach the server/);
    expect(isBusy.value).toBe(false);
  });

  it('stays busy until every running call is finished', async () => {
    const finishers = [];
    vi.stubGlobal('fetch', () => new Promise(resolve => finishers.push(() => resolve({ ok: true, status: 200, json: async () => ({}) }))));
    const { api, isBusy } = await loadModules();
    const first = api('GET', '/api/a');
    const second = api('GET', '/api/b');
    finishers[0]();
    await first;
    expect(isBusy.value).toBe(true);
    finishers[1]();
    await second;
    expect(isBusy.value).toBe(false);
  });
});
