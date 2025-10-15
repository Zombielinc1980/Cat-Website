pip install flask flask-cors pillow

# Cat Lovers Central

A SvelteKit + Python (Flask) web app for cat lovers! Learn about cat breeds, costs, essentials, and take a personality quiz to find your purrfect match.

## Features
- Browse cat breeds and see photos
- Check breed costs
- Calculate monthly essentials spending
- Take a personality quiz to get matched with a cat breed

## Getting Started

### 1. Start the Python Backend
From the `Frontend/NewCatWebsite/Backend` folder:

```powershell
python PythonForWebsite.py
```

- The server runs at http://127.0.0.1:5000
- Images are served from `CatPhotosforPython` automatically

### 2. Start the Svelte Frontend
From the `Frontend/NewCatWebsite` folder:

```powershell
npm install
npm run dev
```

- The frontend runs at http://localhost:5173 (default)
- Make sure the backend is running for data/images

## Project Structure
- `Backend/PythonForWebsite.py` — Python backend (Flask API, data, images)
- `src/routes/` — SvelteKit frontend pages
- `Backend/CatPhotosforPython/` — Cat breed images

## Endpoints
- `/breeds` — List all breeds
- `/breed-info` — POST breed name, get info
- `/breed-cost` — POST breed name, get cost
- `/essentials` — POST monthly spending, get breakdown
- `/quiz` — POST answers, get matched breed
- `/images/<breed>` — Get breed image

## Troubleshooting
- If you see CORS errors, install `flask-cors` in your Python environment:
	```powershell
	pip install flask-cors
	```
- If images don't load, check the backend terminal for errors.

## License
MIT
- Image endpoint: GET /images/<breed>
	- The backend looks up the breed name (case-insensitive) and serves the matching file from `CatPhotosforPython`.
- Other API endpoints:
	- GET /breeds -> returns list of breed names
	- POST /breed-info -> JSON {"breed": "Name"} -> returns info text
	- POST /breed-cost -> JSON {"breed": "Name"} -> returns cost info
	- POST /quiz -> JSON answers -> returns quiz result
	- POST /essentials -> JSON {"monthly": number} -> returns essentials guidance
	- GET /health -> health check

CORS
- If you run frontend and backend on different origins/ports, install `flask-cors` (pip install flask-cors) to avoid CORS blocking. The backend will try to enable CORS if available.

2) Frontend (Svelte)

cd into the frontend folder and install dependencies:

cd Frontend\NewCatWebsite
npm install
npm run dev

- The dev server will likely run on a Vite port such as http://localhost:5173. The Svelte pages call the backend at http://127.0.0.1:5000 by default.

Testing image display and pages
- /breeds: Click a breed to load its image from /images/<breed>
- /costs: Select a breed and click "Get Cost" to view cost and image
- /essentials: Enter a monthly amount and click "Check" (POST /essentials)
- /quiz: Complete the quiz and the frontend will attempt to display the matched cat image

Troubleshooting
- Backend not found: ensure Python server is running on 127.0.0.1:5000. If you changed host/port, update frontend fetch URLs or run backend with desired host/port arguments.
- Image not showing: verify the breed name returned matches a filename in `Backend/CatPhotosforPython` and that the file exists. Filenames are mapped in `PythonForWebsite.py` via `image_map`.
- Svelte compile errors: run `npm run dev` in the frontend folder and watch the terminal for errors. I fixed the initial CSS/markup issues in `src/routes/*`.

Recommended next steps
- Add a small site navigation (header) linking to the pages.
- Improve quiz server response to include a structured `breed` field in the JSON (e.g., {"result": "...", "breed": "Maine Coon"}) for reliable image lookup.
- Add unit tests for the backend endpoints.

If you'd like, I can:
- Add the navigation and a Home page,
- Modify the backend to return a structured JSON including `breed` with quiz results,
- Create a small README in the backend folder documenting the image mapping and how to add images.
