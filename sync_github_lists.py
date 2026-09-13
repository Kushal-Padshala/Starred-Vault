import json
import subprocess
import time

LIST_MAP = {
    "01-AI-Agents-Frameworks": "UL_kwDOCqwZhs4AeU3I",
    "02-Foundation-Models-Inference": "UL_kwDOCqwZhs4AeU1c",
    "03-RAG-Search-Document-AI": "UL_kwDOCqwZhs4AiUV_",
    "04-Speech-Voice-Audio-AI": "UL_kwDOCqwZhs4AeU1d",
    "05-Vision-3D-Creative-Media": "UL_kwDOCqwZhs4AiUWI",
    "06-UI-UX-Animation-Frontend": "UL_kwDOCqwZhs4AeU3J",
    "07-Web-Scraping-Automation": "UL_kwDOCqwZhs4AeU1k",
    "08-Developer-Tools-CLI": "UL_kwDOCqwZhs4AeU1g",
    "09-Networking-Infrastructure-SelfHosted": "UL_kwDOCqwZhs4AiUWJ",
    "10-Security-Hardware-Experiments": "UL_kwDOCqwZhs4AiUWK",
    "11-Trading-Prediction-Markets": "UL_kwDOCqwZhs4AeU1o",
    "12-Curated-Lists-APIs": "UL_kwDOCqwZhs4AeU1l"
}

with open("repo_details.json") as f:
    repos = json.load(f)

mutation = """
mutation($itemId: ID!, $listIds: [ID!]!) {
  updateUserListsForItem(input: {itemId: $itemId, listIds: $listIds}) {
    clientMutationId
  }
}
"""

success = 0
failed = 0

for repo in repos:
    node_id = repo.get("node_id")
    cat_id = repo.get("category_id")
    list_id = LIST_MAP.get(cat_id)
    if not node_id or not list_id:
        continue
    
    cmd = [
        "gh", "api", "graphql",
        "-f", f"query={mutation}",
        "-f", f"itemId={node_id}",
        "-F", f"listIds[]={list_id}"
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0:
        success += 1
    else:
        failed += 1
    time.sleep(0.15)

print(f"Synced {success} repos to GitHub lists, {failed} failed.")
