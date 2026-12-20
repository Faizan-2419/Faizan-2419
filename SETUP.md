# Setup (Windows PowerShell)
Extract the ZIP into a new folder. Back up the existing profile repository before copying these files into it. From the repository root:

```powershell
npm install
npm test
npm run dev
```
Open the local URL printed by Vite. To generate assets:
```powershell
py -m pip install Pillow==11.3.0
py scripts/render.py
npm run build
```
To refresh public repository data locally, run `py scripts/fetch.py`. For contribution data, configure a read-only GitHub token as the environment variable GH_TOKEN locally or as the repository Actions secret PROFILE_READ_TOKEN. Never commit it. Calendar visibility depends on token access. In GitHub Settings > Pages choose GitHub Actions. Push to main and run Update intelligence assets, then Deploy lab. After Pages reports its actual URL, add that URL to the README lab entry. Review links and repository content before publishing. The workflows assume main is the default branch.

Architecture: Python collects REST repository metadata and GraphQL calendar data, writes a JSON snapshot, and generates SVG/GIF assets. Vite builds a static JS site; Three.js renders the procedural sphere, neural network and instanced contribution city. The site reads local JSON without credentials. The retrieval demo is lexical, not a pretrained embedding model. No external paid service is required. Data refresh failures leave committed assets intact; a calendar-only failure preserves the prior calendar. Public repo language bytes exclude forks. No production deployment has been performed here.
