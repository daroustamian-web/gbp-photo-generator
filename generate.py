"""
GBP Photo Generator — AI-generated Google Business Profile lifestyle photos
for home care agencies using Google AI Studio (Nano Banana / Nano Banana Pro).

Usage:
    python3 generate.py --company "Anytime Home Care" --color pink --count 50
    python3 generate.py --company "Best Plus Home Health" --color "royal blue" --count 10 --model nano-banana
    python3 generate.py --dry-run  (preview prompts without generating)

Requires:
    - GOOGLE_API_KEY env var (from https://aistudio.google.com/apikey)
    - pip install requests
"""
import argparse
import base64
import json
import os
import sys
import time
import requests

# ---------------------------------------------------------------------------
# Google AI Studio image generation (self-contained, no external deps)
# ---------------------------------------------------------------------------

GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY", "")
HEADERS_DOWNLOAD = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"}

IMAGE_MODELS = {
    "nano-banana": "gemini-2.5-flash-image",
    "nano-banana-pro": "gemini-3-pro-image-preview",
}

GENERATE_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

# Kie.ai hosting for generated images
UPLOAD_URL = "https://kieai.redpandaai.co/api/file-base64-upload"
KIE_API_KEY = os.environ.get("KIE_API_KEY", "")


def _generate_image(prompt, model="nano-banana-pro"):
    """Generate an image via Google AI Studio. Returns base64 image data."""
    google_model = IMAGE_MODELS.get(model)
    if not google_model:
        raise ValueError(f"Unknown model: {model}. Use: {list(IMAGE_MODELS.keys())}")

    if not GOOGLE_API_KEY:
        raise ValueError("Set GOOGLE_API_KEY env var (from https://aistudio.google.com/apikey)")

    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseModalities": ["TEXT", "IMAGE"]},
    }
    headers = {"x-goog-api-key": GOOGLE_API_KEY, "Content-Type": "application/json"}
    resp = requests.post(GENERATE_URL.format(model=google_model), headers=headers, json=payload, timeout=120)

    if resp.status_code != 200:
        raise Exception(f"Google AI error {resp.status_code}: {resp.text[:300]}")

    result = resp.json()
    parts = result.get("candidates", [{}])[0].get("content", {}).get("parts", [])
    for part in parts:
        if "inlineData" in part:
            return part["inlineData"]["data"], part["inlineData"].get("mimeType", "image/png")

    raise Exception(f"No image in response: {[list(p.keys()) for p in parts]}")


def _upload_to_host(b64_data, filename="photo.jpg"):
    """Upload base64 image to Kie.ai hosting, return URL."""
    if not KIE_API_KEY:
        return None  # Skip hosting, save locally only

    resp = requests.post(UPLOAD_URL, json={
        "base64": f"data:image/jpeg;base64,{b64_data}",
        "fileName": filename,
    }, headers={
        "api-key": KIE_API_KEY,
        "Content-Type": "application/json",
    }, timeout=30)

    if resp.status_code == 200:
        return resp.json().get("data", {}).get("downloadUrl", "")
    return None


# ---------------------------------------------------------------------------
# Prompt templates — 50 GBP lifestyle photo scenarios
# ---------------------------------------------------------------------------

def build_prompts(company_name, polo_color):
    """Build 50 GBP photo prompts for a home care agency."""
    polo = f'a {polo_color} polo shirt with "{company_name.upper()}" embroidered in bold uppercase sans-serif lettering on the left chest'
    style = 'soft warm indoor lighting, shallow depth of field, warm color palette, natural skin tones, professional home care editorial photography style'

    return [
        # --- ADL ASSISTANCE (10) ---
        f'3:2. A female caregiver wearing {polo} helping an elderly woman choose clothes from a bedroom closet, cozy bedroom with neutral tones, both smiling, {style}',
        f'3:2. A male caregiver wearing {polo} gently helping a senior woman put on a light cardigan in a sunlit living room, hardwood floors, bookshelves in background, {style}',
        f'3:2. A young female caregiver wearing {polo} helping an elderly man button his shirt cuffs while sitting on the edge of a bed, soft morning light through sheer curtains, {style}',
        f'3:2. A female caregiver wearing {polo} assisting a senior woman with brushing her hair at a vanity table, mirror reflection visible, warm bathroom lighting, tender moment, {style}',
        f'3:2. A female caregiver wearing {polo} helping an elderly man with his shoes while he sits in a comfortable armchair, cozy living room, compassionate expression, {style}',
        f'3:2. A male caregiver wearing {polo} helping a senior woman organize her medications on a kitchen counter, bright clean kitchen, morning sunlight, organized pill containers, {style}',
        f'3:2. A female caregiver wearing {polo} gently helping an elderly man wash his hands at a bathroom sink, clean white bathroom, respectful caring assistance, {style}',
        f'3:2. A female caregiver wearing {polo} helping a senior man put on his jacket near the front door, entry hallway with coat hooks, friendly smile, {style}',
        f'3:2. A young male caregiver wearing {polo} helping an elderly woman fold laundry together at a dining table, bright kitchen visible in background, teamwork moment, {style}',
        f'3:2. A female caregiver wearing {polo} helping a senior woman apply hand lotion while sitting together on a couch, cozy living room with throw pillows, gentle caring moment, {style}',

        # --- COMPANIONSHIP (10) ---
        f'3:2. A female caregiver wearing {polo} playing chess with an elderly man at a wooden dining table, two coffee mugs, warm kitchen with wood trim, both concentrating, {style}',
        f'3:2. A male caregiver wearing {polo} and an elderly man doing a jigsaw puzzle together on a coffee table, living room setting, both engaged and smiling, {style}',
        f'3:2. A female caregiver wearing {polo} reading a book aloud to a senior woman sitting in a recliner, cozy den with bookshelves, warm lamp light, peaceful atmosphere, {style}',
        f'3:2. A female caregiver wearing {polo} and an elderly woman working on a crossword puzzle together at a kitchen table, reading glasses, pencils, morning light through window, {style}',
        f'3:2. A young female caregiver wearing {polo} watching a tablet screen with a senior man on a couch, video calling family, both waving and smiling at the screen, {style}',
        f'3:2. A male caregiver wearing {polo} and an elderly man tending to potted plants on a sunny windowsill, watering can, green plants, shared hobby moment, {style}',
        f'3:2. A female caregiver wearing {polo} painting watercolors with a senior woman at a table, art supplies spread out, colorful paintings, creative activity, {style}',
        f'3:2. A female caregiver wearing {polo} and an elderly man playing cards at a kitchen table, laughing together, coffee cups, warm casual atmosphere, genuine fun, {style}',
        f'3:2. A male caregiver wearing {polo} and a senior woman knitting together on a couch, yarn and needles, cozy blankets, relaxed afternoon, {style}',
        f'3:2. A female caregiver wearing {polo} and an elderly woman doing a word search together at a breakfast nook, reading glasses, warm morning light, {style}',

        # --- MEAL & KITCHEN (8) ---
        f'3:2. A female caregiver wearing {polo} and an elderly woman cooking together in a bright kitchen, stirring a pot on the stove, fresh vegetables on the counter, warm steam, {style}',
        f'3:2. A male caregiver wearing {polo} serving a plated meal to a senior woman at a nicely set dining table, cloth napkins, flowers on table, warm dining room, {style}',
        f'3:2. A female caregiver wearing {polo} and an elderly woman chopping vegetables together at a kitchen island, cutting board, colorful ingredients, white cabinets, {style}',
        f'3:2. A female caregiver wearing {polo} helping a senior man pour tea from a teapot at a kitchen table, two cups and saucers, cozy tea time ritual, {style}',
        f'3:2. A female caregiver wearing {polo} and an elderly woman baking cookies together, mixing bowl, flour on the counter, joyful baking moment, both wearing aprons over the polo, {style}',
        f'3:2. A male caregiver wearing {polo} setting the table for lunch while a senior man watches and helps arrange silverware, bright dining room, teamwork, {style}',
        f'3:2. A female caregiver wearing {polo} and an elderly man eating breakfast together at a kitchen table, cereal bowls, orange juice, relaxed morning routine, {style}',
        f'3:2. A female caregiver wearing {polo} helping a senior woman prepare a smoothie at a kitchen counter, blender, fresh fruit, bright and healthy atmosphere, {style}',

        # --- MOBILITY & WELLNESS (7) ---
        f'3:2. A female caregiver wearing {polo} helping an elderly woman use a walker in a bright hallway, supportive hand on her back, encouraging smile, safe movement, {style}',
        f'3:2. A male caregiver wearing {polo} helping a senior man stand up from a living room chair, steady supportive grip, careful professional technique, {style}',
        f'3:2. A female caregiver wearing {polo} helping a senior woman navigate porch steps with a handrail, careful steady support, front porch with rocking chairs, {style}',
        f'3:2. A young female caregiver wearing {polo} helping an elderly woman do gentle seated stretching exercises in a living room, encouraging and patient, {style}',
        f'3:2. A female caregiver wearing {polo} checking a blood pressure monitor on a senior woman\'s arm while sitting at a kitchen table, calm reassuring demeanor, {style}',
        f'3:2. A male caregiver wearing {polo} helping a senior man with gentle arm exercises while seated in a comfortable chair, patient guidance, {style}',
        f'3:2. A female caregiver wearing {polo} walking arm in arm with an elderly woman through a covered porch, pleasant natural light filtering in, companionable walk, {style}',

        # --- LIFESTYLE & HOME (8) ---
        f'3:2. A female caregiver wearing {polo} and an elderly man sitting together on a front porch swing, drinking coffee, peaceful morning, garden visible, comfortable conversation, {style}',
        f'3:2. A male caregiver wearing {polo} and a senior woman sitting in a bright living room, chatting over tea, comfortable couch, family photos on the wall, homey atmosphere, {style}',
        f'3:2. A female caregiver wearing {polo} and an elderly woman arranging fresh flowers in a vase on a dining table, bright room, colorful blooms, enjoyable activity, {style}',
        f'3:2. A young female caregiver wearing {polo} and an elderly man sitting at a desk together looking at a computer screen, home office setting, patient technology guidance, {style}',
        f'3:2. A female caregiver wearing {polo} and a senior woman sitting in a sunny breakfast nook, morning coffee, warm light through bay window, relaxed start to the day, {style}',
        f'3:2. A female caregiver wearing {polo} sitting on a couch with a senior woman, looking through a photo album together, nostalgic moment, warm living room with family photos on the wall, {style}',
        f'3:2. A male caregiver wearing {polo} and an elderly woman sharing a cup of coffee at a small kitchen table, warm conversation, steam from mugs, {style}',
        f'3:2. A female caregiver wearing {polo} and a senior man looking out a window together at birds in the garden, binoculars, peaceful contemplative moment, {style}',

        # --- TEAM & PROFESSIONAL (7) ---
        f'3:2. A female caregiver wearing {polo} arriving at a residential front door with a warm smile, carrying a small bag, welcoming house exterior, morning light, friendly arrival, {style}',
        f'3:2. Two female caregivers wearing matching {polo_color} polo shirts with "{company_name.upper()}" embroidered reviewing a care plan together at a kitchen table, clipboard and notes, professional teamwork, {style}',
        f'3:2. A female caregiver wearing {polo} writing notes in a care journal while sitting at a desk in a home office, organized workspace, professional documentation, {style}',
        f'3:2. A female caregiver wearing {polo} waving goodbye to a senior couple at their front door, warm send-off, residential porch, genuine warm farewell, {style}',
        f'3:2. A female caregiver wearing {polo} greeting a senior woman with a warm handshake at the front door, first meeting, welcoming expression, clean residential entrance, {style}',
        f'3:2. A male caregiver wearing {polo} and a female caregiver wearing {polo} standing together outside a home, professional team photo, confident and friendly, {style}',
        f'3:2. A female caregiver wearing {polo} on a phone call while reviewing a clipboard in a bright kitchen, professional scheduling, organized and attentive, {style}',
    ]


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def run(company, color, count, model, output_dir, dry_run=False):
    prompts = build_prompts(company, color)[:count]
    cost_per = 0.04 if model == "nano-banana" else 0.13
    total_cost = len(prompts) * cost_per

    print(f"\n{'='*60}")
    print(f"  GBP Photo Generator — {company}")
    print(f"{'='*60}")
    print(f"  Photos:  {len(prompts)}")
    print(f"  Model:   {model} (${cost_per:.2f}/photo)")
    print(f"  Cost:    ${total_cost:.2f}")
    print(f"  Aspect:  3:2 (landscape)")
    print(f"  Polo:    {color}")
    print(f"  Output:  {output_dir}")
    print(f"{'='*60}\n")

    if dry_run:
        print("DRY RUN — showing prompts:\n")
        for i, p in enumerate(prompts, 1):
            print(f"  [{i:02d}] {p[:130]}...")
        print(f"\nRemove --dry-run to generate.")
        return

    os.makedirs(output_dir, exist_ok=True)
    results = []

    for i, prompt in enumerate(prompts, 1):
        print(f"\n[{i:02d}/{len(prompts)}] Generating...")
        print(f"  {prompt[:110]}...")
        try:
            b64_data, mime = _generate_image(prompt, model=model)

            # Upload to hosting
            hosted_url = _upload_to_host(b64_data, f"gbp-{i:02d}.jpg")

            # Save locally
            ext = ".png" if "png" in mime else ".jpg"
            fname = f"gen-{i:02d}{ext}"
            fpath = os.path.join(output_dir, fname)
            with open(fpath, "wb") as f:
                f.write(base64.b64decode(b64_data))

            size_kb = os.path.getsize(fpath) / 1024
            print(f"  ✓ {fname} ({size_kb:.0f}KB)")
            results.append({"index": i, "file": fname, "url": hosted_url, "status": "ok"})
        except Exception as e:
            print(f"  ✗ Failed: {e}")
            results.append({"index": i, "status": "error", "error": str(e)})

        time.sleep(2)

    # Save manifest
    manifest = os.path.join(output_dir, "manifest.json")
    with open(manifest, "w") as f:
        json.dump({"company": company, "color": color, "model": model, "results": results}, f, indent=2)

    ok = sum(1 for r in results if r["status"] == "ok")
    print(f"\n{'='*60}")
    print(f"  Done: {ok}/{len(prompts)} photos")
    print(f"  Cost: ${ok * cost_per:.2f}")
    print(f"  Output: {output_dir}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate GBP lifestyle photos for home care agencies")
    parser.add_argument("--company", required=True, help="Company name (e.g. 'Anytime Home Care')")
    parser.add_argument("--color", default="pink", help="Polo shirt color (e.g. 'pink', 'royal blue', 'teal')")
    parser.add_argument("--count", type=int, default=50, help="Number of photos (max 50)")
    parser.add_argument("--model", default="nano-banana-pro", choices=["nano-banana", "nano-banana-pro"])
    parser.add_argument("--output", default=None, help="Output directory (default: ./generated/<company-slug>)")
    parser.add_argument("--dry-run", action="store_true", help="Preview prompts without generating")
    args = parser.parse_args()

    output = args.output or os.path.join("generated", args.company.lower().replace(" ", "-"))
    run(args.company, args.color, args.count, args.model, output, args.dry_run)
