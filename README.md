## CTF 규칙

**1. 플래그 형식**
모든 플래그는 `APS{...}` 형식이고 풀이법은 그냥 제 디엠에 몇번 문제 어떻게 풀었다만 얘기해주세요

**2. 플래그 공유 금지**
다른 사람에게 플래그를 직접 알려주는 행위는 금지입니다. 풀이 방법에 대한 힌트 교환은 허용합니다.

**3. 소스코드 열람 및 폴더 열어서 플래그 추출**
챌린지 소스코드(`app.py`)를 직접 열어서 플래그를 확인하는 방식 아니면 소스코드를 수정시켜서 강제로 플레그를 얻는 방식 폴더를 열어서  .txt로 플래그를 얻는방식을 금지합니다.

**4. 다른 취약점**
모든 문제의 취약점은 여러개 입니다 뭐 기존에 있던걸 합친것도있습니다.

**5. 사진캡쳐**
사이트의 플래그가 뜬걸 캡쳐로 해서 풀이법과 함께 제출해주세요 그냥 플레그만 보내면 안됩니다.

**6. 힌트공개**
모든 문제의 힌트는 7일뒤에 공개됩니다

**7. 버그**
만약 버그가 있다면 제 카톡이나 디스코드 메세지로 알려주세요

---

## 실행 방법

### Windows
```bash
# Challenge 1 실행
cd challenge1
run.bat
```

### Mac/Linux
```bash
# 최초 1회: 실행 권한 부여
chmod +x challenge*/run.sh

# Challenge 1 실행
cd challenge1
./run.sh

# 또는 수동 실행
python3 app.py
```

---

## Challenge 1: SQL Injection 풀이

### 빠른 시작
1. `challenge1` 폴더로 이동
2. `run.bat` (Windows) 또는 `./run.sh` (Mac/Linux) 실행
3. `http://localhost:5001` 접속
4. 로그인 페이지에서 SQL Injection 페이로드 입력

### 플래그 획득 방법

**가장 간단한 방법:**
```
아이디: admin' --
비밀번호: (아무거나)
```

**상세 가이드:**
- `challenge1/DETAILED_GUIDE.md` 참고
- 3가지 SQL Injection 기법 설명
- 단계별 플래그 획득 방법

### 다른 챌린지 실행

```bash
# Challenge 2
cd challenge2
run.bat  # Windows

# Challenge 3
cd challenge3
run.bat  # Windows

# ... 이런 식으로 각 챌린지 실행
```

---
