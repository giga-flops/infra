# Server Room - OpenUSD Scene

서버실을 OpenUSD로 모델링한 3D 장면입니다.

## 구조

```
usd/
├── server_room.usda          # 메인 장면 (서버실 전체 조립)
├── assets/
│   ├── server_unit.usda       # 1U 서버 유닛 (컴포넌트)
│   ├── server_rack.usda       # 42U 서버 랙 (서버 유닛 참조)
│   └── hvac_unit.usda         # 항온항습기 (CRAC unit)
├── materials/
│   └── server_room_materials.usda  # 공유 머티리얼 라이브러리
└── viewer.py                  # 장면 검증/뷰어 스크립트
```

## 장면 구성

### 서버실 (10m x 3m x 8m)
- **이중마루**: 30cm 플레넘 공간 (냉기 공급용 타공 타일 포함)
- **벽체/천장**: 4면 벽 + 천장 패널

### 서버 랙 (42U 표준 랙 x 8대)
- **Row A** (A1~A4): 전면 열 - Cold Aisle 방향
- **Row B** (B1~B4): 후면 열 - Hot Aisle 방향 (180도 회전)
- 각 랙에 서버 유닛 장착 (1U 서버 x 26대)
- Hot Aisle / Cold Aisle 배치 구현

### 1U 서버 유닛
- 표준 규격: 48.26cm(W) x 4.445cm(H) x 70cm(D)
- 본체, 페이스플레이트, 전원 LED(녹색), 활동 LED(파란색)

### 항온항습기 (CRAC Unit x 2대)
- 규격: 80cm(W) x 190cm(H) x 90cm(D)
- 상부/하부 통풍구, LCD 디스플레이, 상태 LED
- 냉각수 배관 (입수/출수)
- 서버실 양쪽 벽면에 배치

### 조명
- 천장 직사각형 조명 3개 (RectLight, 5000 intensity)
- 앰비언트 돔 라이트 (DomeLight)

### 카메라
- **Overview**: 전체 조감도
- **AisleView**: 통로 시점
- **RackCloseup**: 랙 근접 촬영
- **HVACView**: 항온항습기 시점

## 사용법

### NVIDIA Omniverse
```
File → Open → server_room.usda
```

### usdview (USD 기본 뷰어)
```bash
usdview server_room.usda
```

### Python 검증
```bash
pip install usd-core
python viewer.py server_room.usda
```

## 기술 사양

| 항목 | 값 |
|------|-----|
| USD 버전 | 1.0 |
| 단위 | centimeters (metersPerUnit = 0.01) |
| Up Axis | Y |
| 셰이더 | UsdPreviewSurface |
| Composition | References (랙 → 서버, 장면 → 랙/HVAC) |

## 확장 포인트

- 서버 유닛에 2U/4U 변형 추가
- 네트워크 스위치, PDU(전원분배장치) 모델 추가
- 케이블 트레이 및 케이블 매니지먼트
- 실시간 온도 데이터 바인딩 (커스텀 속성 활용)
- 냉기 흐름 시뮬레이션 파티클
