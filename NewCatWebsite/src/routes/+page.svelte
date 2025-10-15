
<main class="home-container">
	<h1 class="cat-title">🐾 Cat Lovers Central 🐾</h1>
	<p class="cat-intro">
		Welcome! Discover cat breeds, learn about costs, plan your essentials, and take our personality quiz to find your purrfect feline match.
	</p>
	<img src="https://cdn.pixabay.com/photo/2017/11/09/21/41/cat-2934720_1280.jpg" alt="Cute Cat" class="cat-hero" />
	<nav class="cat-nav">
		<a href="/breeds">Breeds</a>
		<a href="/costs">Costs</a>
		<a href="/essentials">Essentials</a>
		<a href="/quiz">Personality Quiz</a>
	</nav>
</main>

<style>
.home-container {
	max-width: 600px;
	margin: 2rem auto;
	padding: 2rem;
	background: #fff8f0;
	border-radius: 1.5rem;
	box-shadow: 0 2px 16px #0001;
	text-align: center;
}
.cat-title {
	color: #b36a5e;
	font-size: 2.5rem;
	margin-bottom: 1rem;
}
.cat-intro {
	font-size: 1.2rem;
	margin-bottom: 1.5rem;
	color: #444;
}
.cat-hero {
	width: 90%;
	max-width: 420px;
	height: auto;
	border-radius: 1rem;
	margin: 0 auto 1.5rem auto;
	display: block;
	box-shadow: 0 6px 18px rgba(0,0,0,0.06);
}
.cat-nav {
	display: flex;
	justify-content: center;
	gap: 1.5rem;
	margin-top: 1.5rem;
}
.cat-nav a {
	color: #b36a5e;
	font-weight: bold;
	text-decoration: none;
	font-size: 1.1rem;
	padding: 0.5rem 1rem;
	border-radius: 0.5rem;
	transition: background 0.2s;
}
.cat-nav a:hover {
	background: #ffe5d0;
}
</style>
