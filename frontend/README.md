# ExoSense frontend

Run these commands from `frontend/` with Node.js 22 and npm.

```sh
npm ci
npm run dev
```

Open [127.0.0.1:3000](http://127.0.0.1:3000) and select **Use demo light curve**
to load the bundled synthetic CSV. You can also choose a local file.
Both paths simulate results in the browser using file size and random values.
The page does not send files to a server or run a trained model.
Next.js downloads Geist from Google Fonts during compilation.

The separate client in `lib/api.ts` defaults to `http://localhost:8000`.
To change it, set `NEXT_PUBLIC_API_URL` to an API origin without a trailing
slash in `frontend/.env.local` before starting Next.js or building the app.
The demo needs no API or environment variables.

## Checks

```sh
npm run type-check
npm run lint
npm test
npm run build
```
