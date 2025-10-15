<script lang="ts">
import { API_BASE } from '$lib/config';

let answers = {
  loves_attention: '',
  very_active: '',
  prefers_independence: '',
  enjoys_luxury: '',
  likes_outdoors: '',
  lives_in_apartment: '',
  has_allergies: '',
  likes_unique_looks: '',
  has_other_pets: '',
  likes_cuddles: '',
  prefers_quiet: '',
  travels_often: ''
};

let result = '';
let error = '';
let imageUrl = '';

async function submitQuiz() {
  try {
    const res = await fetch(`${API_BASE}/quiz`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(answers)
    });
    const data = await res.json();
    if (data.result) {
      result = data.result;
      // Prefer a structured `breed` field from the backend if present.
  let breed = data.breed || '';
      if (!breed) {
        // Try to extract the breed name from the result string as a fallback
        const match = data.result.match(/([A-Za-z ]+)( cat| is|:|$|\.|,)/);
        if (match) {
          breed = match[1].trim();
        }
      }
      if (breed) {
        imageUrl = `${API_BASE}/images/${encodeURIComponent(breed)}`;
      } else {
        imageUrl = '';
      }
    } else error = data.error || 'No result.';
  } catch (e) {
    error = 'Failed to submit quiz.';
  }
}
</script>

<div class="container">
  <h1 class="cat-title">Cat Personality Quiz</h1>
  <form class="card quiz-form" on:submit|preventDefault={submitQuiz}>
    <label>Do you love giving attention to your cat?
      <select bind:value={answers.loves_attention} required>
        <option value="">Select</option>
        <option value="y">Yes</option>
        <option value="n">No</option>
      </select>
    </label>
    <label>Do you want a very active cat?
      <select bind:value={answers.very_active} required>
        <option value="">Select</option>
        <option value="y">Yes</option>
        <option value="n">No</option>
      </select>
    </label>
    <label>Do you prefer an independent cat?
      <select bind:value={answers.prefers_independence} required>
        <option value="">Select</option>
        <option value="y">Yes</option>
        <option value="n">No</option>
      </select>
    </label>
    <label>Do you enjoy pampering/luxury for your cat?
      <select bind:value={answers.enjoys_luxury} required>
        <option value="">Select</option>
        <option value="y">Yes</option>
        <option value="n">No</option>
      </select>
    </label>
    <label>Do you like an outdoor-friendly cat?
      <select bind:value={answers.likes_outdoors} required>
        <option value="">Select</option>
        <option value="y">Yes</option>
        <option value="n">No</option>
      </select>
    </label>
    <label>Do you live in an apartment?
      <select bind:value={answers.lives_in_apartment} required>
        <option value="">Select</option>
        <option value="y">Yes</option>
        <option value="n">No</option>
      </select>
    </label>
    <label>Do you or family members have allergies?
      <select bind:value={answers.has_allergies} required>
        <option value="">Select</option>
        <option value="y">Yes</option>
        <option value="n">No</option>
      </select>
    </label>
    <label>Do you prefer unique-looking breeds?
      <select bind:value={answers.likes_unique_looks} required>
        <option value="">Select</option>
        <option value="y">Yes</option>
        <option value="n">No</option>
      </select>
    </label>
    <label>Do you have other pets at home?
      <select bind:value={answers.has_other_pets} required>
        <option value="">Select</option>
        <option value="y">Yes</option>
        <option value="n">No</option>
      </select>
    </label>
    <label>Do you like cuddly lap cats?
      <select bind:value={answers.likes_cuddles} required>
        <option value="">Select</option>
        <option value="y">Yes</option>
        <option value="n">No</option>
      </select>
    </label>
    <label>Do you prefer a quiet cat?
      <select bind:value={answers.prefers_quiet} required>
        <option value="">Select</option>
        <option value="y">Yes</option>
        <option value="n">No</option>
      </select>
    </label>
    <label>Do you travel often?
      <select bind:value={answers.travels_often} required>
        <option value="">Select</option>
        <option value="y">Yes</option>
        <option value="n">No</option>
      </select>
    </label>
    <button class="primary" type="submit">Get My Cat Match</button>
  </form>

  {#if result}
    <div class="quiz-result">{result}</div>
    {#if imageUrl}
      <div class="cat-image-container">
        <img src={imageUrl} alt="Matched cat" class="cat-image" on:error={() => imageUrl=''} />
      </div>
    {/if}
  {/if}
  {#if error}
    <p class="error">{error}</p>
  {/if}
</div>

<style>
.cat-title { color: var(--cat-accent); text-align: center; margin-top: 0.5rem; }
.quiz-form { max-width: 520px; margin: 0 auto; display: flex; flex-direction: column; gap: 1rem; }
select, button { font-size: 1.05rem; padding: 0.5rem 1rem; border-radius: 8px; border: 1px solid #f0e6df; }
button.primary { background: var(--cat-accent); color: white; border: none; }
.quiz-result { text-align: center; font-size: 1.1rem; color: #2e8b57; margin-top: 1rem; }
.error { color: #b22222; text-align: center; }
.cat-image-container { text-align: center; margin: 1.5rem 0; }
.cat-image { max-width: 320px; max-height: 320px; border-radius: 12px; box-shadow: 0 6px 18px rgba(0,0,0,0.06); background: var(--card); }
</style>
