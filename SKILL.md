---
name: gbp-photos
description: Generate AI lifestyle photos for a home care agency's Google Business Profile. Creates branded photos with company name on polo shirts using Google AI Studio.
---

# GBP Photo Generator

Generate 50 professional lifestyle photos for a home care agency's Google Business Profile. Photos feature caregivers in branded polo shirts interacting with seniors in realistic home settings.

## What you need from the user

1. **Company name** (required) — goes on the polo shirt
2. **Brand color** (required) — polo shirt color (e.g. "pink", "royal blue", "teal", "navy")
3. **Photo count** — default 50, can do fewer for testing
4. **Model** — `nano-banana-pro` (higher quality, $0.13/photo) or `nano-banana` (faster, $0.04/photo). Default: `nano-banana-pro`

## How to run

### Quick start (from this repo)
```bash
export GOOGLE_API_KEY="your-key-here"
python3 generate.py --company "Company Name" --color "brand color" --count 50
```

### Dry run first (preview prompts, no cost)
```bash
python3 generate.py --company "Company Name" --color pink --dry-run
```

### Test batch (5 photos to check quality)
```bash
python3 generate.py --company "Company Name" --color pink --count 5
```

## Cost

| Model | Per Photo | 50 Photos |
|-------|-----------|-----------|
| Nano Banana | $0.04 | $2.00 |
| Nano Banana Pro | $0.13 | $6.50 |

**Always show the cost breakdown and get user confirmation before generating.**

## Photo categories (50 total)

- 10 ADL assistance (dressing, grooming, medications)
- 10 companionship (games, puzzles, crafts, video calls)
- 8 meal & kitchen scenes
- 7 mobility & wellness
- 8 lifestyle & home
- 7 team & professional

## Style anchors (locked in)

All prompts include these style modifiers for consistent, editorial-quality output:
- `soft warm indoor lighting, shallow depth of field`
- `warm color palette, natural skin tones`
- `professional home care editorial photography style`
- 3:2 landscape aspect ratio
- Tight framing, two people close together

## Output

Photos save to `generated/<company-slug>/` with a `manifest.json` tracking all results.

## Requirements

- `GOOGLE_API_KEY` env var (from https://aistudio.google.com/apikey)
- `pip install requests`
- Optional: `KIE_API_KEY` for cloud hosting URLs (photos always save locally regardless)

## Tips

- Indoor scenes produce the best results — outdoor shots tend to lose quality
- The embroidered text works best when the polo is a solid, distinct color
- Nano Banana Pro produces noticeably more photorealistic skin and fabric textures
- If text rendering is poor on some photos, re-generate those specific indices
