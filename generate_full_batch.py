"""
Generate 45 GBP-style lifestyle photos for Anytime Home Care LLC.
All Nano Banana Pro. Style locked to match nbp-05 (best test result):
- Soft warm indoor lighting, shallow depth of field
- Tight framing, two people close together
- Warm color palette, natural skin tones
- Professional home care editorial photography style
"""
import sys, os, time, json, requests
sys.path.insert(0, os.path.expanduser("~/creative-engine"))
from tools.providers.google import submit_image

HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"}
OUTPUT_DIR = os.path.expanduser("~/anytime-home-care-gbp/generated")
os.makedirs(OUTPUT_DIR, exist_ok=True)

POLO = 'a pink polo shirt with "ANYTIME HOME CARE" embroidered in dark magenta bold uppercase sans-serif lettering on the left chest'
STYLE = 'soft warm indoor lighting, shallow depth of field, warm color palette, natural skin tones, professional home care editorial photography style'

PROMPTS = [
    # --- ADL ASSISTANCE (10) ---
    f'3:2. A female caregiver wearing {POLO} helping an elderly woman choose clothes from a bedroom closet, cozy bedroom with neutral tones, both smiling, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} gently helping a senior woman put on a light cardigan in a sunlit living room, hardwood floors, bookshelves in background, {STYLE}',
    f'3:2. A young female caregiver wearing {POLO} helping an elderly man button his shirt cuffs while sitting on the edge of a bed, soft morning light through sheer curtains, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} assisting a senior woman with brushing her hair at a vanity table, mirror reflection visible, warm bathroom lighting, tender moment, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} helping an elderly man with his shoes while he sits in a comfortable armchair, cozy living room, compassionate expression, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} helping a senior woman organize her medications on a kitchen counter, bright clean kitchen, morning sunlight, organized pill containers, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} gently helping an elderly man wash his hands at a bathroom sink, clean white bathroom, respectful caring assistance, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} helping a senior man put on his jacket near the front door, entry hallway with coat hooks, friendly smile, {STYLE}',
    f'3:2. A young male caregiver wearing {POLO} helping an elderly woman fold laundry together at a dining table, bright kitchen visible in background, teamwork moment, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} helping a senior woman apply hand lotion while sitting together on a couch, cozy living room with throw pillows, gentle caring moment, {STYLE}',

    # --- COMPANIONSHIP (10) ---
    f'3:2. A female caregiver wearing {POLO} playing chess with an elderly man at a wooden dining table, two coffee mugs, warm kitchen with wood trim, both concentrating, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} and an elderly man doing a jigsaw puzzle together on a coffee table, living room setting, both engaged and smiling, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} reading a book aloud to a senior woman sitting in a recliner, cozy den with bookshelves, warm lamp light, peaceful atmosphere, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} and an elderly woman working on a crossword puzzle together at a kitchen table, reading glasses, pencils, morning light through window, {STYLE}',
    f'3:2. A young female caregiver wearing {POLO} watching a tablet screen with a senior man on a couch, video calling family, both waving and smiling at the screen, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} and an elderly man tending to potted plants on a sunny windowsill, watering can, green plants, shared hobby moment, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} painting watercolors with a senior woman at a table, art supplies spread out, colorful paintings, creative activity, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} and an elderly man playing cards at a kitchen table, laughing together, coffee cups, warm casual atmosphere, genuine fun, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} and a senior woman knitting together on a couch, yarn and needles, cozy blankets, relaxed afternoon, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} and an elderly woman doing a word search together at a breakfast nook, reading glasses, warm morning light, {STYLE}',

    # --- MEAL & KITCHEN (8) ---
    f'3:2. A male caregiver wearing {POLO} serving a plated meal to a senior woman at a nicely set dining table, cloth napkins, flowers on table, warm dining room, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} and an elderly woman chopping vegetables together at a kitchen island, cutting board, colorful ingredients, white cabinets, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} helping a senior man pour tea from a teapot at a kitchen table, two cups and saucers, cozy tea time ritual, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} and an elderly woman baking cookies together, mixing bowl, flour on the counter, joyful baking moment, both wearing aprons over the polo, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} setting the table for lunch while a senior man watches and helps arrange silverware, bright dining room, teamwork, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} and an elderly man eating breakfast together at a kitchen table, cereal bowls, orange juice, relaxed morning routine, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} helping a senior woman prepare a smoothie at a kitchen counter, blender, fresh fruit, bright and healthy atmosphere, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} and an elderly woman sharing a cup of coffee at a small kitchen table, warm conversation, steam from mugs, {STYLE}',

    # --- MOBILITY & WELLNESS (7) ---
    f'3:2. A female caregiver wearing {POLO} helping an elderly woman use a walker in a bright hallway, supportive hand on her back, encouraging smile, safe movement, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} helping a senior man stand up from a living room chair, steady supportive grip, careful professional technique, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} helping a senior woman navigate porch steps with a handrail, careful steady support, front porch with rocking chairs, {STYLE}',
    f'3:2. A young female caregiver wearing {POLO} helping an elderly woman do gentle seated stretching exercises in a living room, encouraging and patient, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} checking a blood pressure monitor on a senior woman\'s arm while sitting at a kitchen table, calm reassuring demeanor, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} helping a senior man with gentle arm exercises while seated in a comfortable chair, patient guidance, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} walking arm in arm with an elderly woman through a covered porch, pleasant natural light filtering in, companionable walk, {STYLE}',

    # --- LIFESTYLE & HOME (5) ---
    f'3:2. A female caregiver wearing {POLO} and an elderly man sitting together on a front porch swing, drinking coffee, peaceful morning, garden visible, comfortable conversation, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} and a senior woman sitting in a bright living room, chatting over tea, comfortable couch, family photos on the wall, homey atmosphere, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} and an elderly woman arranging fresh flowers in a vase on a dining table, bright room, colorful blooms, enjoyable activity, {STYLE}',
    f'3:2. A young female caregiver wearing {POLO} and an elderly man sitting at a desk together looking at a computer screen, home office setting, patient technology guidance, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} and a senior woman sitting in a sunny breakfast nook, morning coffee, warm light through bay window, relaxed start to the day, {STYLE}',

    # --- TEAM & PROFESSIONAL (5) ---
    f'3:2. A female caregiver wearing {POLO} arriving at a residential front door with a warm smile, carrying a small bag, welcoming house exterior, morning light, friendly arrival, {STYLE}',
    f'3:2. Two female caregivers wearing matching pink polo shirts with "ANYTIME HOME CARE" embroidered reviewing a care plan together at a kitchen table, clipboard and notes, professional teamwork, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} writing notes in a care journal while sitting at a desk in a home office, organized workspace, professional documentation, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} waving goodbye to a senior couple at their front door, warm send-off, residential porch, genuine warm farewell, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} greeting a senior woman with a warm handshake at the front door, first meeting, welcoming expression, clean residential entrance, {STYLE}',
]


def run(dry_run=True):
    count = len(PROMPTS)
    cost = count * 0.13

    print(f"\n{'='*60}")
    print(f"  Anytime Home Care — Full Batch (Nano Banana Pro)")
    print(f"{'='*60}")
    print(f"  Photos:     {count}")
    print(f"  Model:      Nano Banana Pro")
    print(f"  Cost:       {count} x $0.13 = ${cost:.2f}")
    print(f"  Aspect:     3:2 (landscape)")
    print(f"  Resolution: 1K")
    print(f"  Output:     {OUTPUT_DIR}")
    print(f"  Numbering:  gen-06 through gen-{count + 5:02d}")
    print(f"{'='*60}\n")

    if dry_run:
        print("DRY RUN — showing all prompts:\n")
        for i, p in enumerate(PROMPTS, 1):
            print(f"  [{i:02d}] {p[:130]}...")
        print(f"\nTo generate, run: python3 generate_full_batch.py --go")
        return

    results = []
    for i, prompt in enumerate(PROMPTS, 1):
        idx = i + 5  # offset past 5 test photos
        print(f"\n[{i:02d}/{count}] Generating gen-{idx:02d}...")
        print(f"  Prompt: {prompt[:110]}...")
        try:
            result = submit_image(
                prompt,
                aspect_ratio="3:2",
                resolution="1K",
                model="nano-banana-pro"
            )
            url = result.get("result_url", "")
            fname = f"gen-{idx:02d}.jpg"
            fpath = os.path.join(OUTPUT_DIR, fname)

            # Download (User-Agent required for Cloudflare)
            resp = requests.get(url, headers=HEADERS, timeout=30)
            resp.raise_for_status()
            with open(fpath, "wb") as f:
                f.write(resp.content)
            size_kb = os.path.getsize(fpath) / 1024
            print(f"  ✓ Saved: {fname} ({size_kb:.0f}KB)")
            results.append({"index": idx, "file": fname, "url": url, "status": "ok"})
        except Exception as e:
            print(f"  ✗ Failed: {e}")
            results.append({"index": idx, "status": "error", "error": str(e)})

        time.sleep(2)

    # Save manifest
    manifest_path = os.path.join(OUTPUT_DIR, "manifest_full.json")
    with open(manifest_path, "w") as f:
        json.dump(results, f, indent=2)

    succeeded = sum(1 for r in results if r["status"] == "ok")
    actual_cost = succeeded * 0.13
    print(f"\n{'='*60}")
    print(f"  Done: {succeeded}/{count} photos generated")
    print(f"  Cost: ${actual_cost:.2f}")
    print(f"  Manifest: {manifest_path}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    dry = "--go" not in sys.argv
    run(dry_run=dry)
