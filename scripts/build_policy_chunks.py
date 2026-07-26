"""
Parses policies/*.md into retrieval chunks (one per top-level numbered
section) and writes compliance-assistant/policy_chunks.json — the "index"
the Compliance Policy Assistant demo retrieves from client-side.

This is a real (if simple) keyword-retrieval index over real chunked
content, not a placeholder — it's what makes the demo's citations
verifiable against the source policy text.
"""
import json
import re
import glob
import os

POLICY_DIR = "/Users/ahankent/genai-governance-platform/policies"
OUT_PATH = "/Users/ahankent/genai-governance-platform/compliance-assistant/policy_chunks.json"

chunks = []
chunk_id = 1

for path in sorted(glob.glob(os.path.join(POLICY_DIR, "*.md"))):
    with open(path) as f:
        text = f.read()

    title_match = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    policy_title = title_match.group(1).strip() if title_match else os.path.basename(path)

    id_match = re.search(r"\*\*Policy ID:\*\*\s*([A-Z0-9\-]+)", text)
    policy_id = id_match.group(1) if id_match else "POL-UNK"

    reviewed_match = re.search(r"\*\*Last Reviewed:\*\*\s*([\d\-]+)", text)
    last_reviewed = reviewed_match.group(1) if reviewed_match else ""

    # split on top-level numbered sections: "## N. Title"
    sections = re.split(r"\n(?=## \d+\.\s)", text)
    for sec in sections:
        m = re.match(r"## (\d+)\.\s+(.+)", sec.strip())
        if not m:
            continue
        sec_num, sec_title = m.group(1), m.group(2).strip()
        body = sec.strip()
        # strip the heading line itself from the body for cleaner display
        body_lines = body.split("\n", 1)
        body_text = body_lines[1].strip() if len(body_lines) > 1 else ""
        chunks.append({
            "id": f"CHK-{chunk_id:03d}",
            "policyId": policy_id,
            "policyTitle": policy_title,
            "lastReviewed": last_reviewed,
            "sectionNum": sec_num,
            "sectionTitle": sec_title,
            "citation": f"{policy_title}, Section {sec_num} ({sec_title})",
            "text": body_text,
        })
        chunk_id += 1

with open(OUT_PATH, "w") as f:
    json.dump(chunks, f, indent=2)

print(f"Wrote {len(chunks)} chunks from {len(glob.glob(os.path.join(POLICY_DIR, '*.md')))} policies.")
