<script lang="ts">
import { API_BASE } from '$lib/config';
let monthly = '';
let result = '';
let error = '';

async function checkEssentials() {
  try {
    const res = await fetch(`${API_BASE}/essentials`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ monthly })
    });
    const data = await res.json();
    if (data.result) result = data.result;
    else error = data.error || 'No result.';
  } catch (e) {
    error = 'Failed to check essentials.';
  }
}
</script>

<div class="container">
  <h1 class="cat-title">Essentials Spending</h1>
  <div class="card essentials-form">
    <label for="monthly-input">How much do you want to spend monthly on cat essentials?</label>
    <input id="monthly-input" type="number" bind:value={monthly} min="0" />
    <button class="primary" on:click={checkEssentials} disabled={!monthly}>Check</button>
  </div>

  {#if result}
    <div class="essentials-result">{result}</div>
  {/if}
  {#if error}
    <p class="error">{error}</p>
  {/if}
</div>

<style>
.cat-title { color: var(--cat-accent); text-align: center; margin-top: 0.5rem; }
.essentials-form { max-width: 480px; margin: 0 auto; display: flex; flex-direction: column; gap: 1rem; }
input { padding: 0.5rem; border-radius: 8px; border: 1px solid #f0e6df; font-size: 1.05rem; }
button.primary { background: var(--cat-accent); color: white; border: none; }
.essentials-result { text-align: center; font-size: 1.1rem; color: #2e8b57; margin-top: 1rem; }
.error { color: #b22222; text-align: center; }
</style>
