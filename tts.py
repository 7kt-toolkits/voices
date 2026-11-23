"""CapCut TTS Core - Token & Synthesis"""

import hashlib
import time
import json
import requests
import websocket

WS_URL = "wss://sami-sg1.byteintlapi.com/internal/api/v1/ws"
TOKEN_URL = "https://edit-api-sg.capcut.com/lv/v1/common/tts/token"

_token_cache = {"token": None, "app_key": None, "expires": 0}


def _create_signature(path: str) -> tuple[str, str]:
    device_time = str(int(time.time()))
    sign_string = "|".join(["9e2c", path[-7:], "7", "5.8.0", device_time, "", "11ac"])
    return hashlib.md5(sign_string.encode()).hexdigest(), device_time


def get_token() -> tuple[str, str]:
    """Get TTS token (cached for 5 minutes)"""
    now = time.time()
    if _token_cache["token"] and now < _token_cache["expires"]:
        return _token_cache["token"], _token_cache["app_key"]

    sign, device_time = _create_signature("/lv/v1/common/tts/token")
    headers = {
        "Appvr": "5.8.0",
        "Device-Time": device_time,
        "Origin": "https://www.capcut.com",
        "Pf": "7",
        "Sign": sign,
        "Sign-Ver": "1",
        "Content-Type": "application/json",
    }
    resp = requests.post(TOKEN_URL, headers=headers, json={}, timeout=10)
    data = resp.json()

    if data.get("ret") != "0":
        raise Exception(f"Token error: {data.get('errmsg', 'Unknown')}")

    _token_cache["token"] = data["data"]["token"]
    _token_cache["app_key"] = data["data"]["app_key"]
    _token_cache["expires"] = now + 300
    return _token_cache["token"], _token_cache["app_key"]


def synthesize(text: str, speaker: str, speed: int = 10, pitch: int = 10, volume: int = 10) -> bytes:
    """Synthesize text to audio bytes (MP3)"""
    token, app_key = get_token()
    audio_chunks = []
    error = None

    def on_message(ws, msg):
        nonlocal error
        if isinstance(msg, bytes):
            audio_chunks.append(msg)
        else:
            try:
                d = json.loads(msg)
                if d.get("event") == "TaskFinished":
                    ws.close()
                elif d.get("event") == "TaskFailed":
                    error = d.get("status_text", "Synthesis failed")
                    ws.close()
            except json.JSONDecodeError:
                pass

    def on_open(ws):
        payload = json.dumps({
            "text": text,
            "speaker": speaker,
            "pitch": pitch,
            "speed": speed,
            "volume": volume,
            "rate": 24000,
            "appid": "348188"
        })
        ws.send(json.dumps({
            "token": token,
            "appkey": app_key,
            "namespace": "TTS",
            "event": "StartTask",
            "payload": payload
        }))

    ws = websocket.WebSocketApp(
        WS_URL,
        on_open=on_open,
        on_message=on_message,
        on_error=lambda w, e: None,
        on_close=lambda w, c, m: None
    )
    ws.run_forever()

    if error:
        raise Exception(error)
    if not audio_chunks:
        raise Exception("No audio received")

    return b"".join(audio_chunks)
