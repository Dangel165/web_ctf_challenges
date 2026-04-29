#!/bin/bash
cd "$(dirname "$0")"

echo "========================================"
echo " Challenge 12 시작"
echo " 서버: http://localhost:5012"
echo "========================================"
echo ""

# Python 찾기
PYTHON=""

# python3 확인
if command -v python3 &> /dev/null; then
    PYTHON="python3"
# python 확인
elif command -v python &> /dev/null; then
    # Python 버전 확인 (3.x인지)
    if python --version 2>&1 | grep -q "Python 3"; then
        PYTHON="python"
    fi
fi

# Python을 찾지 못한 경우
if [ -z "$PYTHON" ]; then
    echo "❌ Python 3가 설치되어 있지 않습니다."
    echo ""
    echo "설치 방법:"
    echo "  macOS: brew install python3"
    echo "  Ubuntu/Debian: sudo apt install python3 python3-pip"
    echo "  Fedora: sudo dnf install python3 python3-pip"
    echo ""
    exit 1
fi

echo "✅ Python 발견: $PYTHON"
$PYTHON --version
echo ""

# pip 확인
PIP=""
if command -v pip3 &> /dev/null; then
    PIP="pip3"
elif command -v pip &> /dev/null; then
    PIP="pip"
else
    echo "⚠️  pip를 찾을 수 없습니다. $PYTHON -m pip 사용"
    PIP="$PYTHON -m pip"
fi

# requirements.txt가 있으면 의존성 설치
if [ -f "../requirements.txt" ]; then
    echo "📦 필요한 라이브러리 설치 중..."
    $PIP install -q -r ../requirements.txt 2>&1 | grep -v "already satisfied" || true
    echo "✅ 라이브러리 설치 완료"
    echo ""
fi

echo "🚀 서버 시작 중... (Ctrl+C로 종료)"
echo ""
$PYTHON app.py
