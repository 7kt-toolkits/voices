# CapCut TTS Service

Microservice cung cấp Text-to-Speech với giọng tiếng Việt từ CapCut.

## Cài đặt

```bash
pip install -r requirements.txt
```

## Chạy

```bash
python main.py
# hoặc
uvicorn main:app --reload
```

Server chạy tại: http://localhost:8000

## API

### Lấy danh sách giọng

```bash
GET /voices
GET /voices?gender=female
```

### Text-to-Speech

```bash
# POST (JSON)
POST /tts
{
  "text": "Xin chào",
  "voice_id": "BV421_vivn_streaming",
  "speed": 10,
  "pitch": 10
}

# GET (query params)
GET /tts?text=Xin%20chào&voice_id=BV421_vivn_streaming
```

Response: `audio/mpeg` (MP3)

## Docker

```bash
docker build -t capcut-tts .
docker run -p 8000:8000 capcut-tts
```

## Giọng có sẵn

| ID | Tên | Giới tính |
|----|-----|-----------|
| BV421_vivn_streaming | Nhỏ Ngọt Ngào | Nữ |
| vi_female_huong | Giọng Nữ Phổ Thông | Nữ |
| BV074_streaming | Cô Gái Hoạt Ngôn | Nữ |
| BV562_streaming | Mai | Nữ |
| multi_male_felipe_uranus_bigtts | Giọng Nam Trầm | Nam |
| BV075_streaming | Thanh Niên Tự Tin | Nam |
| BV560_streaming | Alex Đại Đế | Nam |

Xem đầy đủ tại `/voices`

## Lưu ý

- API này sử dụng endpoint nội bộ của CapCut (reverse-engineered)
- Không cần đăng ký hay API key
- Có thể bị thay đổi/block bất cứ lúc nào
- Chỉ dùng cho mục đích nghiên cứu
