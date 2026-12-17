# Start here: dmsinstitute.org

This is the source for the [dmsinstitute.org](https://dmsinstitute.org) website: a static site served by a Cloudflare Worker. It includes the institute directory, the in-browser Model Discovery demo (`/discover/`), the FEL Precision Dictionary (`/fel/`) and the papers list.

## Setup

```bash
npm install
cp .dev.vars.example .dev.vars     # local settings for wrangler
npm run dev                        # wrangler dev
npm run test:discover              # Model Discovery engine tests
npm run check                      # tests + a dry-run deploy build
```

Deployment (`npm run deploy`) is done by maintainers only.

## Read in

- [README.md](README.md): URL map, what is public and what is gated, FEL dictionary rules.
- `src/`: Worker source. `public/`: static pages and assets, including `public/fel/dictionary.json` (the seed dictionary).
- `scripts/test-model-discovery.js`: tests for the in-browser discovery engine.

## Good first tasks

1. Add Model Discovery test cases in `scripts/test-model-discovery.js` for a known system (for example a damped oscillator) and check out-of-sample fit.
2. Propose new FEL dictionary senses in `public/fel/dictionary.json`: one definition per sense, `depends_on` only on already-defined terms, no cycles.
3. Accessibility and mobile-layout fixes on public pages.
4. Improve error messages in `/discover/` when a CSV or WAV file cannot be parsed.

## How to contribute

1. Create a branch from `main` (for example `fix/short-description`).
2. Keep each change small and focused on one thing.
3. Run the checks listed above before you push.
4. Open a pull request against `main` on [DMSI Git](https://git.dmsinstitute.org/DMSI) and describe what changed and how you checked it.
5. Run `npm run check` before pushing. Do not point other DMSI hostnames at this Worker; the README lists which hosts live elsewhere.

## Who to ask

David (DMSI). Open an issue on DMSI Git for questions, or mention it in your pull request.
