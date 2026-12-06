import { computed, ref } from 'vue';

/* Counts the calls to the server that are running right now.
   A page shows "Working..." when the count is above 0 (see components/common/BusyBar.vue). */
const running = ref(0);
export const isBusy = computed(() => running.value > 0);

export function workStarted() { running.value += 1; }
export function workFinished() { running.value = Math.max(0, running.value - 1); }
