<script lang="ts">
import { onMount } from 'svelte';
import { API_BASE } from '$lib/config';
let breeds: string[] = [];

let selected = '';
let cost = '';
let error = '';
let imageUrl = '';
let breedInput = '';

onMount(async () => {
  try {
  const res = await fetch(`${API_BASE}/breeds`);
  const data = await res.json();
    breeds = data.breeds;
  } catch (e) {
    error = 'Failed to load breeds.';
  }
});

async function getCost() {
  if (!selected) return;
  try {
    const res = await fetch(`${API_BASE}/breed-cost`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ breed: selected })
    });
    const data = await res.json();
    if (data.cost) cost = data.cost;
    else error = data.error || 'No cost found.';
  imageUrl = `${API_BASE}/images/${encodeURIComponent(selected)}`;
  } catch (e) {
    error = 'Failed to fetch cost.';
    imageUrl = '';
  }
}
</script>

<div class="container">
  <h1 class="cat-title">Breed Costs</h1>
  {#if error}
    <p class="error">{error}</p>
  {/if}

  <div class="card">
    <form class="breed-search" on:submit|preventDefault={async () => { if (breedInput) { selected = breedInput; await getCost(); } }}>
      <input placeholder="Enter a breed name" bind:value={breedInput} />
      <button class="primary" type="submit">Get Cost</button>
    </form>

    {#if cost}
      <div class="cost-result">Estimated Cost: <b>{cost}</b></div>
      {#if imageUrl}
        <div class="cat-image-container">
          <img src={imageUrl} alt={selected + ' cat'} class="cat-image" on:error={() => imageUrl=''} />
          <div class="cat-image-label">{selected}</div>
        </div>
      {/if}
    {/if}
  </div>
</div>

<style>
.cat-title { color: var(--cat-accent); text-align: center; margin-top: 0.5rem; }
.card { padding: 1rem; }
button { display: block; margin: 1rem auto; font-size: 1.05rem; padding: 0.5rem 1rem; border-radius: 8px; border: 1px solid #f0e6df; }
button.primary { background: var(--cat-accent); color: white; border: none; }
.cost-result { text-align: center; font-size: 1.15rem; color: #2e8b57; margin-top: 1rem; }
.error { color: #b22222; text-align: center; }
.cat-image-container { text-align: center; margin: 1.5rem 0; }
.cat-image { max-width: 320px; max-height: 320px; border-radius: 12px; box-shadow: 0 6px 18px rgba(0,0,0,0.06); background: var(--card); }
.cat-image-label { margin-top: 0.5rem; font-size: 1.05rem; color: var(--cat-accent); }
</style>
