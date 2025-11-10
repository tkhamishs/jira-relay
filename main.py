from fastapi import FastAPI, Request
import requests, google.auth.transport.requests, google.oauth2.id_token

app = FastAPI()
TARGET_URL = "https://us-central1-api-project-1007442182715.cloudfunctions.net/jira-webhook-proxy"

@app.post("/webhook")
async def relay(req: Request):
    payload = await req.json()
    auth_req = google.auth.transport.requests.Request()
    token = google.oauth2.id_token.fetch_id_token(auth_req, TARGET_URL)
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    resp = requests.post(TARGET_URL, headers=headers, json=payload)
    return {"status": resp.status_code, "target_response": resp.text}

