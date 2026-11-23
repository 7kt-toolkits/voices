"""Vietnamese voices for CapCut TTS"""

VOICES = [
    {"id": "BV421_vivn_streaming", "name": "Nhỏ Ngọt Ngào", "gender": "female", "style": "sweet"},
    {"id": "vi_female_huong", "name": "Giọng Nữ Phổ Thông", "gender": "female", "style": "standard"},
    {"id": "BV074_streaming_dsp", "name": "Giọng Bé", "gender": "child", "style": "cute"},
    {"id": "BV074_streaming", "name": "Cô Gái Hoạt Ngôn", "gender": "female", "style": "cheerful"},
    {"id": "BV075_streaming_vibrato_dsp", "name": "Việt Méo", "gender": "neutral", "style": "effect"},
    {"id": "BV562_streaming", "name": "Mai", "gender": "female", "style": "natural"},
    {"id": "multi_female_yangguangnv_uranus_bigtts", "name": "Ban Mai", "gender": "female", "style": "bright"},
    {"id": "multi_female_richgirl_uranus_bigtts", "name": "Review Phim", "gender": "female", "style": "narrator"},
    {"id": "multi_female_quanweinv_uranus_bigtts", "name": "Bản Tin 1", "gender": "female", "style": "news"},
    {"id": "multi_female_stokie_uranus_bigtts", "name": "Review Phim 4", "gender": "female", "style": "narrator"},
    {"id": "multi_female_sisi_uranus_bigtts", "name": "Bản Tin Nữ", "gender": "female", "style": "news"},
    {"id": "multi_female_daqi_uranus_bigtts", "name": "Review Phim 3", "gender": "female", "style": "narrator"},
    {"id": "multi_female_kiwi_uranus_bigtts", "name": "Sunny Idol", "gender": "female", "style": "idol"},
    {"id": "BV075_streaming_demon_dsp", "name": "Kenny Đại Đế", "gender": "male", "style": "effect"},
    {"id": "BV075_streaming_robot_dsp", "name": "Robot VN", "gender": "neutral", "style": "robot"},
    {"id": "multi_male_felipe_uranus_bigtts", "name": "Giọng Nam Trầm", "gender": "male", "style": "deep"},
    {"id": "multi_female_peiqi_uranus_bigtts", "name": "Giọng Gái Mới Lớn", "gender": "female", "style": "young"},
    {"id": "BV075_streaming", "name": "Thanh Niên Tự Tin", "gender": "male", "style": "confident"},
    {"id": "BV560_streaming", "name": "Alex Đại Đế", "gender": "male", "style": "natural"},
]

VOICE_MAP = {v["id"]: v for v in VOICES}


def get_voice(voice_id: str) -> dict | None:
    return VOICE_MAP.get(voice_id)


def list_voices(gender: str = None) -> list:
    if gender:
        return [v for v in VOICES if v["gender"] == gender]
    return VOICES
