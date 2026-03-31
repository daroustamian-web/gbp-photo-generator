# GBP Photo Generator

AI-generated Google Business Profile lifestyle photos for home care agencies.

## Quick Start

```bash
export GOOGLE_API_KEY="your-key"
python3 generate.py --company "Company Name" --color pink --count 50
```

See SKILL.md for full usage instructions.

## Key Details

- Uses Google AI Studio (Nano Banana / Nano Banana Pro) for image generation
- Photos save locally to `generated/<company-slug>/`
- Optional Kie.ai hosting if `KIE_API_KEY` is set
- Always confirm cost with user before generating
- Nano Banana Pro ($0.13/photo) recommended for best quality
- All prompts use locked style anchors for consistent editorial look
