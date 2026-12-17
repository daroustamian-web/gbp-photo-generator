"""
Generate GBP-style lifestyle photos for Anytime Home Care LLC.
Style: warm natural lighting, real home interiors, genuine caregiver-senior interaction.
Caregiver wears PINK polo with "ANYTIME HOME CARE" text embroidered on the chest.
No logo graphic — just the company name in bold uppercase sans-serif lettering.

Test batch: 3 x Nano Banana + 2 x Nano Banana Pro for quality comparison.
"""
import sys, os, time, json, requests
sys.path.insert(0, os.path.expanduser("~/creative-engine"))
from tools.providers.google import submit_image

HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"}

OUTPUT_DIR = os.path.expanduser("~/anytime-home-care-gbp/generated")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Brand details
BRAND = "ANYTIME HOME CARE"
POLO_DESC = 'a pink polo shirt with "ANYTIME HOME CARE" embroidered in dark magenta bold uppercase sans-serif lettering on the left chest'

# --- TEST BATCH: 3 Nano Banana + 2 Nano Banana Pro ---
TEST_PROMPTS = [
    # --- NANO BANANA (3) ---
    {
        "model": "nano-banana",
        "prompt": f'3:2. A female caregiver wearing {POLO_DESC} helping an elderly woman arrange fresh flowers in a vase on a dining table, bright warm living room, natural window light, both smiling, genuine caring moment, professional home care photography style',
    },
    {
        "model": "nano-banana",
        "prompt": f'3:2. A male caregiver wearing {POLO_DESC} playing cards with a senior man at a kitchen table, coffee mugs on the table, warm afternoon light through window, laughing together, authentic companionship moment',
    },
    {
        "model": "nano-banana",
        "prompt": f'3:2. A female caregiver wearing {POLO_DESC} helping an elderly man with a gentle walk through a garden path, light arm support, green plants and flowers around, beautiful outdoor light, compassionate professional care',
    },

    # --- NANO BANANA PRO (2) ---
    {
        "model": "nano-banana-pro",
        "prompt": f'3:2. A female caregiver wearing {POLO_DESC} and an elderly woman cooking together in a bright kitchen, stirring a pot on the stove, fresh vegetables on the counter, warm steam, collaborative cooking, natural warm light',
    },
    {
        "model": "nano-banana-pro",
        "prompt": f'3:2. A young female caregiver wearing {POLO_DESC} sitting on a couch with a senior woman, looking through a photo album together, nostalgic moment, warm living room with family photos on the wall, soft afternoon light',
    },
]


def run(dry_run=True):
    nb_count = sum(1 for p in TEST_PROMPTS if p["model"] == "nano-banana")
    nbp_count = sum(1 for p in TEST_PROMPTS if p["model"] == "nano-banana-pro")
    nb_cost = nb_count * 0.04
    nbp_cost = nbp_count * 0.13
    total_cost = nb_cost + nbp_cost

    print(f"\n{'='*60}")
    print(f"  Anytime Home Care — GBP Photo Generator (TEST BATCH)")
    print(f"{'='*60}")
    print(f"  Nano Banana:     {nb_count} photos × $0.04 = ${nb_cost:.2f}")
    print(f"  Nano Banana Pro: {nbp_count} photos × $0.13 = ${nbp_cost:.2f}")
    print(f"  Total cost:      ${total_cost:.2f}")
    print(f"  Aspect ratio:    3:2 (landscape)")
    print(f"  Resolution:      1K")
    print(f"  Output:          {OUTPUT_DIR}")
    print(f"{'='*60}\n")

    if dry_run:
        print("DRY RUN — showing all prompts:\n")
        for i, item in enumerate(TEST_PROMPTS, 1):
            model_label = "NB " if item["model"] == "nano-banana" else "NBP"
            print(f"  [{i}] [{model_label}] {item['prompt'][:120]}...")
        print(f"\nTo generate, run: python generate_gbp_photos.py --go")
        return

    results = []
    for i, item in enumerate(TEST_PROMPTS, 1):
        model = item["model"]
        prompt = item["prompt"]
        model_label = "Nano Banana" if model == "nano-banana" else "Nano Banana Pro"
        prefix = "nb" if model == "nano-banana" else "nbp"

        print(f"\n[{i}/{len(TEST_PROMPTS)}] Generating with {model_label}...")
        print(f"  Prompt: {prompt[:100]}...")
        try:
            result = submit_image(
                prompt,
                aspect_ratio="3:2",
                resolution="1K",
                model=model
            )
            url = result.get("result_url", "")
            fname = f"{prefix}-{i:02d}.jpg"
            fpath = os.path.join(OUTPUT_DIR, fname)

            # Download the image (User-Agent required to bypass Cloudflare)
            resp = requests.get(url, headers=HEADERS, timeout=30)
            resp.raise_for_status()
            with open(fpath, "wb") as img_f:
                img_f.write(resp.content)
            size_kb = os.path.getsize(fpath) / 1024
            print(f"  ✓ Saved: {fname} ({size_kb:.0f}KB)")
            results.append({"index": i, "file": fname, "model": model, "url": url, "status": "ok"})
        except Exception as e:
            print(f"  ✗ Failed: {e}")
            results.append({"index": i, "model": model, "status": "error", "error": str(e)})

        time.sleep(2)  # rate limit buffer

    # Save manifest
    manifest_path = os.path.join(OUTPUT_DIR, "manifest.json")
    with open(manifest_path, "w") as f:
        json.dump(results, f, indent=2)

    succeeded = sum(1 for r in results if r["status"] == "ok")
    print(f"\n{'='*60}")
    print(f"  Done: {succeeded}/{len(TEST_PROMPTS)} photos generated")
    nb_ok = sum(1 for r in results if r["status"] == "ok" and r["model"] == "nano-banana")
    nbp_ok = sum(1 for r in results if r["status"] == "ok" and r["model"] == "nano-banana-pro")
    actual_cost = nb_ok * 0.04 + nbp_ok * 0.13
    print(f"  Cost: ${actual_cost:.2f}")
    print(f"  Manifest: {manifest_path}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    dry = "--go" not in sys.argv
    run(dry_run=dry)
