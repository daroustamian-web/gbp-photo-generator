"""
Generate 35 service-specific GBP photos for Anytime Home Care LLC.
7 categories × 5 variations each. All Nano Banana Pro.
"""
import sys, os, time, json, base64, requests
sys.path.insert(0, os.path.expanduser("~/creative-engine"))
from tools.providers.google import submit_image

HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"}
OUTPUT_DIR = os.path.expanduser("~/anytime-home-care-gbp/generated/services")
os.makedirs(OUTPUT_DIR, exist_ok=True)

POLO = 'a pink polo shirt with "ANYTIME HOME CARE" embroidered in dark magenta bold uppercase sans-serif lettering on the left chest'
STYLE = 'soft warm indoor lighting, shallow depth of field, warm color palette, natural skin tones, professional home care editorial photography style'

PROMPTS = [
    # --- HEALTHY MEAL PREPARATION (5) ---
    f'3:2. A female caregiver wearing {POLO} standing beside a seated elderly woman at a wooden dining table, serving a plated healthy meal with vegetables, glass of water on table, warm dining room, genuine caring interaction, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} placing a bowl of fresh soup in front of a senior man at a kitchen table, bread and salad visible, bright clean kitchen, attentive service, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} and an elderly woman preparing a healthy salad together at a kitchen counter, chopping fresh vegetables, cutting board, colorful ingredients, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} setting down a plate of grilled chicken and steamed vegetables for a senior woman at a nicely set dining table, warm evening light, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} helping an elderly man prepare a nutritious smoothie in a bright kitchen, blender on counter, fresh berries and bananas, healthy meal prep moment, {STYLE}',

    # --- LIGHT HOUSEKEEPING (5) ---
    f'3:2. A female caregiver wearing {POLO} wiping down a wooden dining table with a spray bottle and cloth, clean bright dining room, wooden chairs around the table, focused professional cleaning, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} vacuuming a living room carpet, cozy living room with couch and side tables, tidy organized space, warm afternoon light, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} loading dishes into a dishwasher in a bright kitchen, clean countertops, organized kitchen, helpful household task, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} dusting a bookshelf in a cozy living room, feather duster, family photos on shelves, warm natural light, meticulous cleaning, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} folding fresh laundry on a bed in a tidy bedroom, neatly stacked towels, bright clean room, warm sunlight through window, {STYLE}',

    # --- TRANSPORTATION ASSISTANCE & ERRANDS (5) ---
    f'3:2. A female caregiver wearing {POLO} sitting in the driver seat of a sedan, smiling warmly, hands on steering wheel, bright daylight through windshield, ready to transport client, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} helping an elderly woman get into the passenger side of a car, holding the door open, supportive hand, residential driveway, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} walking alongside a senior man through a grocery store aisle, pushing a shopping cart, helping with errands, bright store lighting, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} helping an elderly woman carry grocery bags from the car to the front porch, residential setting, teamwork, warm afternoon light, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} and a senior woman walking into a pharmacy together, glass doors, bright entrance, errand assistance, professional and friendly, {STYLE}',

    # --- SENIOR COMPANIONSHIP SERVICES (5) ---
    f'3:2. A female caregiver wearing {POLO} sitting on a couch facing a smiling senior woman, warm conversation, relaxed body language, cozy living room with plants, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} and an elderly man sitting together at a kitchen table laughing over coffee, genuine connection, warm morning light, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} and a senior woman looking at family photos together on a tablet, sitting close on a couch, warm bonding moment, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} and an elderly woman doing a craft project together at a dining table, scissors and paper, creative activity, bright room, {STYLE}',
    f'3:2. A young female caregiver wearing {POLO} sitting in an armchair across from a senior man in a recliner, engaged conversation, comfortable living room, afternoon light, {STYLE}',

    # --- 24 HOUR HOME CARE ASSISTANCE (5) ---
    f'3:2. A female caregiver wearing {POLO} helping an elderly woman use a walker beside a bed, supportive hand on her back, bedroom with soft lamp light, attentive nighttime care, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} checking on a senior man resting in bed, adjusting pillows, warm bedside lamp, calm reassuring presence, overnight care, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} helping an elderly woman stand from a bedside, steady supportive grip, bedroom with curtains drawn, morning light peeking in, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} sitting beside a senior woman in bed, reading to her from a book, warm lamp light, peaceful bedtime routine, gentle caring moment, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} bringing a glass of water to an elderly man sitting up in bed at night, bedside table with lamp, attentive round-the-clock care, {STYLE}',

    # --- RESPITE CARE (5) ---
    f'3:2. A female caregiver wearing {POLO} being greeted at the front door by a family member who is handing off care, residential entrance, warm handoff moment, both smiling, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} arriving at a home with a small bag, family member opening the door looking relieved, bright front porch, welcoming arrival, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} sitting with a senior woman on a couch while a family member waves goodbye in the background, smooth transition, warm living room, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} chatting with a daughter and her elderly mother at the kitchen table, clipboard with care notes, professional handoff discussion, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} playing a board game with an elderly man at a dining table while a family member watches from the doorway smiling, relief and trust, {STYLE}',

    # --- HOSPICE CARE SUPPORT SERVICES (5) ---
    f'3:2. A female caregiver wearing {POLO} gently holding the hand of an elderly person lying in bed, close-up of hands touching, soft bedside lamp light, compassionate tender moment, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} sitting quietly beside a senior woman in bed, reading softly, warm muted bedroom light, peaceful comforting presence, {STYLE}',
    f'3:2. A male caregiver wearing {POLO} gently adjusting blankets for an elderly woman resting in bed, careful tender touch, warm soft lighting, dignified compassionate care, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} holding both hands of a senior man sitting in a recliner, looking into his eyes with warmth, soft natural light, emotional supportive moment, {STYLE}',
    f'3:2. A female caregiver wearing {POLO} placing a hand on the shoulder of an elderly woman sitting by a window, peaceful contemplative moment, soft diffused light, gentle comfort, {STYLE}',
]

CATEGORIES = [
    "meal-prep", "meal-prep", "meal-prep", "meal-prep", "meal-prep",
    "housekeeping", "housekeeping", "housekeeping", "housekeeping", "housekeeping",
    "transportation", "transportation", "transportation", "transportation", "transportation",
    "companionship", "companionship", "companionship", "companionship", "companionship",
    "24hr-care", "24hr-care", "24hr-care", "24hr-care", "24hr-care",
    "respite", "respite", "respite", "respite", "respite",
    "hospice", "hospice", "hospice", "hospice", "hospice",
]


def run(dry_run=True):
    count = len(PROMPTS)
    cost = count * 0.13

    print(f"\n{'='*60}")
    print(f"  Anytime Home Care — Service Photos (Nano Banana Pro)")
    print(f"{'='*60}")
    print(f"  Photos:  {count} (7 categories × 5 variations)")
    print(f"  Cost:    ${cost:.2f}")
    print(f"  Output:  {OUTPUT_DIR}")
    print(f"{'='*60}\n")

    if dry_run:
        print("DRY RUN:\n")
        for i, p in enumerate(PROMPTS, 1):
            print(f"  [{i:02d}] [{CATEGORIES[i-1]:15s}] {p[:110]}...")
        print(f"\nTo generate: python3 generate_services.py --go")
        return

    results = []
    cat_count = {}

    for i, prompt in enumerate(PROMPTS, 1):
        cat = CATEGORIES[i - 1]
        cat_count[cat] = cat_count.get(cat, 0) + 1
        n = cat_count[cat]

        print(f"\n[{i:02d}/{count}] {cat} #{n}...")
        print(f"  {prompt[:110]}...")
        try:
            result = submit_image(prompt, aspect_ratio="3:2", resolution="1K", model="nano-banana-pro")
            url = result.get("result_url", "")
            fname = f"{cat}-{n:02d}.jpg"
            fpath = os.path.join(OUTPUT_DIR, fname)

            resp = requests.get(url, headers=HEADERS, timeout=30)
            resp.raise_for_status()
            with open(fpath, "wb") as f:
                f.write(resp.content)

            size_kb = os.path.getsize(fpath) / 1024
            print(f"  ✓ {fname} ({size_kb:.0f}KB)")
            results.append({"index": i, "file": fname, "category": cat, "url": url, "status": "ok"})
        except Exception as e:
            print(f"  ✗ Failed: {e}")
            results.append({"index": i, "category": cat, "status": "error", "error": str(e)})

        time.sleep(2)

    manifest = os.path.join(OUTPUT_DIR, "manifest.json")
    with open(manifest, "w") as f:
        json.dump(results, f, indent=2)

    ok = sum(1 for r in results if r["status"] == "ok")
    print(f"\n{'='*60}")
    print(f"  Done: {ok}/{count} — Cost: ${ok * 0.13:.2f}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    dry = "--go" not in sys.argv
    run(dry_run=dry)
