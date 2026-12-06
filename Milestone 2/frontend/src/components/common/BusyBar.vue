<script setup>
import { onBeforeUnmount, ref, watch } from 'vue';
import { isBusy } from '../../composables/useBusy';

/* A bar and a message at the top while the server works. It waits a moment first, so quick answers do not flicker.
   While it shows, the buttons are dimmed and cannot be pressed twice (see .is-busy in components.css). */
const SHOW_AFTER = 250;   // milliseconds
const SLOW_AFTER = 6000;  // after 6 seconds we explain why it takes long
const showing = ref(false);
const slow = ref(false);
let showTimer = null;
let slowTimer = null;

watch(isBusy, busy => {
  clearTimeout(showTimer);
  clearTimeout(slowTimer);
  if (!busy) {
    showing.value = false;
    slow.value = false;
    document.body.classList.remove('is-busy');
    return;
  }
  showTimer = setTimeout(() => { showing.value = true; document.body.classList.add('is-busy'); }, SHOW_AFTER);
  slowTimer = setTimeout(() => { slow.value = true; }, SLOW_AFTER);
});

onBeforeUnmount(() => { clearTimeout(showTimer); clearTimeout(slowTimer); });
</script>

<template>
  <div v-if="showing" class="busy" role="status" aria-live="polite">
    <div class="busy-bar"></div>
    <div class="busy-text">
      <span class="spinner" aria-hidden="true"></span>
      <span v-if="!slow">Working… please wait.</span>
      <span v-else>Still working… the server may have been asleep, this can take up to a minute.</span>
    </div>
  </div>
</template>
