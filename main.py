"""CapCut TTS Microservice"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import Response
from pydantic import BaseModel, Field

from tts import synthesize
from voices import list_voices, get_voice, VOICES

app = FastAPI(
    title="CapCut TTS Service",
    description="Text-to-Speech microservice using CapCut voices",
    version="1.0.0"
)


class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000, description="Text to synthesize")
    voice_id: str = Field(default="BV421_vivn_streaming", description="Voice ID")
    speed: int = Field(default=10, ge=1, le=20, description="Speed (1-20, default 10)")
    pitch: int = Field(default=10, ge=1, le=20, description="Pitch (1-20, default 10)")
    volume: int = Field(default=10, ge=1, le=20, description="Volume (1-20, default 10)")


class VoiceInfo(BaseModel):
    id: str
    name: str
    gender: str
    style: str


@app.get("/")
def root():
    return {"service": "capcut-tts", "version": "1.0.0", "voices": len(VOICES)}


@app.get("/voices", response_model=list[VoiceInfo])
def get_voices(gender: str = Query(None, description="Filter by gender: male, female, child, neutral")):
    """List available Vietnamese voices"""
    return list_voices(gender)


@app.get("/voices/{voice_id}", response_model=VoiceInfo)
def get_voice_info(voice_id: str):
    """Get voice info by ID"""
    voice = get_voice(voice_id)
    if not voice:
        raise HTTPException(status_code=404, detail="Voice not found")
    return voice


@app.post("/tts", response_class=Response)
def text_to_speech(req: TTSRequest):
    """Convert text to speech, returns MP3 audio"""
    voice = get_voice(req.voice_id)
    if not voice:
        raise HTTPException(status_code=400, detail=f"Invalid voice_id: {req.voice_id}")

    try:
        audio = synthesize(req.text, req.voice_id, req.speed, req.pitch, req.volume)
        return Response(content=audio, media_type="audio/mpeg")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/tts")
def tts_get(
    text: str = Query(..., min_length=1, max_length=5000),
    voice_id: str = Query(default="BV421_vivn_streaming"),
    speed: int = Query(default=10, ge=1, le=20),
    pitch: int = Query(default=10, ge=1, le=20),
    volume: int = Query(default=10, ge=1, le=20)
):
    """GET endpoint for TTS (convenient for testing)"""
    voice = get_voice(voice_id)
    if not voice:
        raise HTTPException(status_code=400, detail=f"Invalid voice_id: {voice_id}")

    try:
        audio = synthesize(text, voice_id, speed, pitch, volume)
        return Response(content=audio, media_type="audio/mpeg")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
