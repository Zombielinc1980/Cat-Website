<script lang="ts">
import { onMount } from 'svelte';
import { API_BASE } from '$lib/config';

let breeds: string[] = [];
let error = '';
let selected = '';
let imageUrl = '';
let breedQuery = '';
let breedInfo = '';

async function showImage(breed: string) {
  selected = breed;
  // The backend expects the breed name as in the list
  imageUrl = `${API_BASE}/images/${encodeURIComponent(breed)}`;
}

async function fetchBreed(breedName: string) {
  try {
    const res = await fetch(`${API_BASE}/breed-info`, {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ breed: breedName })
    });
    if (res.ok) {
      const data = await res.json();
      breedInfo = data.info || '';
      selected = data.breed || breedName;
      imageUrl = `${API_BASE}/images/${encodeURIComponent(selected)}`;
    } else {
      const j = await res.json();
      breedInfo = j.error || 'Breed not found.';
      imageUrl = '';
    }
  } catch (e) {
    breedInfo = 'Failed to fetch breed info.';
  }
}

onMount(async () => {
  try {
    const res = await fetch(`${API_BASE}/breeds`);
    const data = await res.json();
    breeds = data.breeds;
  } catch (e) {
    error = 'Failed to load breeds.';
  }
});
</script>

<div class="container">
  <h1 class="cat-title">Cat Breeds</h1>
  {#if error}
    <p class="error">{error}</p>
  {:else}
    <div class="card">
      <form class="breed-search" on:submit|preventDefault={async () => { if (breedQuery) { await fetchBreed(breedQuery); } }}>
        <input placeholder="Enter a breed name" bind:value={breedQuery} />
        <button type="submit">Lookup</button>
      </form>
    </div>

    {#if imageUrl}
      <div class="cat-image-container">
        <img src={imageUrl} alt={selected + ' cat'} class="cat-image" on:error={() => imageUrl=''} />
        <div class="cat-image-label">{selected}</div>
      </div>
    {/if}
    {#if breedInfo}
      <div class="card">{breedInfo}</div>
    {/if}
  {/if}
</div>

<style>
.cat-title {
  color: var(--cat-accent);
  text-align: center;
  margin-top: 0.5rem;
}
.cat-image-container {
  text-align: center;
  margin: 1.5rem 0 2rem 0;
}
.cat-image {
  max-width: 320px;
  max-height: 320px;
  border-radius: 12px;
  box-shadow: 0 6px 18px rgba(0,0,0,0.06);
  background: var(--card);
}
.cat-image-label {
  margin-top: 0.5rem;
  font-size: 1.05rem;
  color: var(--cat-accent);
}
.breed-search { display:flex; gap:0.5rem; margin-bottom:1rem; }
.breed-search input { flex:1; padding:0.5rem; border-radius:8px; border:1px solid #f0e6df }
.breed-search button { padding:0.5rem 0.8rem; border-radius:8px; background:var(--cat-accent); color:white; border:none }
.breed-search { display:flex; gap:0.5rem; margin-bottom:1rem; }
.breed-search input { flex:1; padding:0.5rem; border-radius:8px; border:1px solid #f0e6df }
.breed-search button { padding:0.5rem 0.8rem; border-radius:8px; background:var(--cat-accent); color:white; border:none }
.error { color: #b22222; text-align: center; }
</style>
