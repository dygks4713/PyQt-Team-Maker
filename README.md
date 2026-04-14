# 🎲 PyQt-Team-Maker (랜덤 조 편성기)

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![PyQt5](https://img.shields.io/badge/PyQt5-GUI-brightgreen.svg)
PyQt5를 이용하여 제작한 직관적이고 가벼운 **랜덤 조 편성(팀 빌딩) 애플리케이션**입니다. 
명단을 입력하고 원하는 조 개수를 설정하면, 랜덤하게 섞어 공평하게 팀을 나누어 줍니다.

## ✨ 주요 기능 (Features)

- **쉬운 명단 입력**: 멤버 목록을 줄바꿈(Enter), 공백(Space), 또는 쉼표(`,`)로 자유롭게 구분하여 입력할 수 있습니다.
- **공평한 조 편성**: 라운드 로빈(Round-robin) 방식을 채택하여 각 조의 인원수가 최대한 균등하게 배분됩니다.
- **깔끔한 결과 화면**: 편성된 조 결과가 한눈에 보기 쉬운 표(Table) 형태로 출력됩니다.
- **완전 랜덤 배정**: Python의 `random.shuffle()`을 활용하여 매번 새로운 조합을 만들어냅니다.

## 🛠️ 설치 및 실행 방법 (Installation & Usage)

### 1. 요구 사항 (Prerequisites)
이 프로그램을 실행하려면 Python 3.x 환경과 `PyQt5` 라이브러리가 필요합니다.

```bash
# PyQt5 설치
pip install PyQt5