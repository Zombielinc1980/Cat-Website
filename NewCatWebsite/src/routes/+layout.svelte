
<script lang="ts">
	import '../app.css';
	import favicon from '$lib/assets/favicon.svg';
	let { children } = $props();
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
</svelte:head>

<nav class="main-nav">
	<div class="nav-left">
		<a href="/" class="logo-link">
			<!-- small icon used on very narrow screens to avoid text clipping -->
			<img src="/src/lib/assets/favicon.svg" alt="Cat Lovers Central" class="logo-icon" />
			<!-- full logo with text shown on wider screens -->
			<img src="/src/lib/assets/logo.svg" alt="Cat Lovers Central" class="logo-full" />
		</a>
	</div>
	<div class="nav-center">
		<a href="/breeds">Breeds</a>
		<a href="/costs">Costs</a>
		<a href="/essentials">Essentials</a>
		<a href="/quiz">Quiz</a>
	</div>
</nav>

<div class="page-content container">
	{@render children?.()}
</div>

<style>
.main-nav {
	display: flex;
	align-items: center;
	justify-content: flex-start; /* left flow while center is absolutely centered */
	position: relative; /* container for absolute centering */
	background: #ffe5d0;
	padding: 0.6rem 1rem;
	border-radius: 0 0 1rem 1rem;
	margin-bottom: 1.5rem;
	box-shadow: 0 2px 8px #0001;
}
.nav-left { display:flex; align-items:center; z-index:2 }
.nav-center { position: absolute; left:50%; top:50%; transform: translate(-50%, -50%); display:flex; gap:1.2rem; align-items:center; white-space:nowrap; z-index:1 }
.logo-full { height: 40px; margin-left: 0.4rem; width: auto; max-width: 240px; display: block }
.logo-icon { height: 32px; display: none; width: auto }
.logo-link { display: inline-flex; align-items: center; overflow: visible; padding: 0.1rem 0.4rem; border-radius: 0.5rem }
.main-nav a {
	color: #b36a5e;
	font-weight: 600;
	text-decoration: none;
	font-size: 1.1rem;
	padding: 0.4rem 1rem;
	border-radius: 0.5rem;
	transition: background 0.2s;
	white-space: nowrap;
}
.main-nav a:hover {
	background: #fff8f0;
}
.page-content {
	min-height: 60vh;
	max-width: 900px;
	margin: 0 auto;
}

@media (max-width: 640px) {
	.nav-center {
		position: static;
		transform: none;
		margin: 0 auto;
		flex: 1;
		justify-content: center;
	}
	.main-nav { padding: 0.5rem 0.75rem }
}

/* show compact icon on very small screens to avoid clipping the text in narrow pill */
@media (max-width: 480px) {
	.logo-full { display: none }
	.logo-icon { display: block }
	.logo-link { padding: 0.15rem 0.35rem; min-width: 44px }
}
</style>
