/* The menu shows the weekly check-in pages when the backend is on.
   They were once hidden by an old "preview page" setting, so a user could not reach them. */
import { describe, it, expect, beforeEach, vi } from 'vitest';
import { createSSRApp, h } from 'vue';
import { renderToString } from 'vue/server-renderer';

beforeEach(() => {
  vi.resetModules();
  vi.stubEnv('VITE_API_URL', 'http://api.test/');
});

async function menuFor(role) {
  const { createRouter, createMemoryHistory } = await import('vue-router');
  const { session } = await import('../src/services/auth');
  const AppHeader = (await import('../src/components/common/AppHeader.vue')).default;
  session.value = { id: 1, name: 'Test Person', role };
  const router = createRouter({ history: createMemoryHistory(), routes: [{ path: '/:any(.*)*', component: { render: () => null } }] });
  router.push('/');
  await router.isReady();
  const app = createSSRApp({ render: () => h(AppHeader) });
  app.use(router);
  return renderToString(app);
}

describe('menu with the backend on', () => {
  it('shows the check-ins link to a student', async () => {
    expect(await menuFor('student')).toContain('href="/student/checkins"');
  });

  it('shows the check-ins link to a mentor', async () => {
    expect(await menuFor('mentor')).toContain('href="/mentor/checkins"');
  });

  it('shows the Pulse link to the admin', async () => {
    expect(await menuFor('admin')).toContain('href="/admin/pulse"');
  });
});
