"""
Generate 10 extra GBP photos: 5 In-Facility Care + 5 End-of-Life Care.
Nano Banana Pro. Queued after the 35 service photos.
"""
import sys, os, time, json, requests
sys.path.insert(0, os.path.expanduser("~/creative-engine"))
from tools.providers.google import submit_image

HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"}
OUTPUT_DIR = os.path.expanduser("~/anytime-home-care-gbp/generated/services")
os.makedirs(OUTPUT_DIR, exist_ok=True)

POLO = 'a pink polo shirt with "ANYTIME HOME CARE" embroidered in dark magenta bold uppercase sans-serif lettering on the left chest'
STYLE = 'soft warm indoor lighting, shallow depth of field, warm color palette, natural skin tones, professional home care editorial photography style'

PROMPTS = [
    # --- IN-FACILITY CARE (5) ---
    ("in-facility", f'3:2. A female caregiver wearing {POLO} sitting beside an elderly woman in a wheelchair in an assisted living facility room, holding her hand and chatting, medical bed and curtain visible in background, warm personal attention in an institutional setting, {STYLE}'),
    ("in-facility", f'3:2. A female caregiver wearing {POLO} helping an elderly man with grooming at a small vanity in an assisted living room, adjusting his collar, medical call button on wall, one-on-one personal care in a facility, {STYLE}'),
    ("in-facility", f'3:2. A female caregiver wearing {POLO} sitting beside a senior woman at a facility dining table, gently helping her eat from a plate, tray and water cup visible, patient feeding assistance, bright facility dining area, {STYLE}'),
    ("in-facility", f'3:2. A male caregiver wearing {POLO} walking slowly alongside an elderly woman using a walker in a long facility hallway, supportive hand near her back, handrails on walls, attentive fall prevention, {STYLE}'),
    ("in-facility", f'3:2. A female caregiver wearing {POLO} standing at a nurses station in an assisted living facility, speaking with a nurse in scrubs, clipboard in hand, professional advocacy conversation, bright facility corridor, {STYLE}'),

    # --- END-OF-LIFE CARE (5) ---
    ("end-of-life", f'3:2. A female caregiver wearing {POLO} gently adjusting pillows and blankets for a peaceful elderly woman resting in bed, soft lamp light, serene comfortable bedroom, ensuring comfort and dignity, {STYLE}'),
    ("end-of-life", f'3:2. A female caregiver wearing {POLO} sitting beside a bed holding the hand of an elderly man, quiet compassionate presence, soft muted lighting, warm blankets, peaceful and dignified atmosphere, {STYLE}'),
    ("end-of-life", f'3:2. A female caregiver wearing {POLO} speaking gently with an adult daughter in a hallway outside a bedroom, emotional support for the family, comforting hand on her shoulder, soft natural light, {STYLE}'),
    ("end-of-life", f'3:2. A male caregiver wearing {POLO} carefully assisting an elderly woman sip water from a cup while she rests in bed, tender personal care, soft bedside lamp, calm and patient, {STYLE}'),
    ("end-of-life", f'3:2. A female caregiver wearing {POLO} placing a warm blanket over a senior man resting peacefully in a recliner by a window, soft diffused light, flowers on the windowsill, ensuring peace and comfort, {STYLE}'),
]


def run(dry_run=True):
    count = len(PROMPTS)
    cost = count * 0.13

    print(f"\n{'='*60}")
    print(f"  Anytime Home Care — In-Facility + End-of-Life (NBP)")
    print(f"{'='*60}")
    print(f"  Photos:  {count} (5 in-facility + 5 end-of-life)")
    print(f"  Cost:    ${cost:.2f}")
    print(f"  Output:  {OUTPUT_DIR}")
    print(f"{'='*60}\n")

    if dry_run:
        print("DRY RUN:\n")
        for i, (cat, p) in enumerate(PROMPTS, 1):
            print(f"  [{i:02d}] [{cat:15s}] {p[:110]}...")
        print(f"\nTo generate: python3 generate_extra.py --go")
        return

    results = []
    cat_count = {}

    for i, (cat, prompt) in enumerate(PROMPTS, 1):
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

    ok = sum(1 for r in results if r["status"] == "ok")
    print(f"\n{'='*60}")
    print(f"  Done: {ok}/{count} — Cost: ${ok * 0.13:.2f}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    dry = "--go" not in sys.argv
    run(dry_run=dry)
