# QR 코드 생성기 (Tkinter GUI)

간단한 GUI 프로그램으로 링크(또는 텍스트)를 입력하면 QR코드를 생성하고 미리보기 또는 PNG로 저장할 수 있습니다.

설치 (Windows):

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

실행:

```powershell
python QRcode.py
```

사용법:
- 창에 링크를 입력하고 `생성` 버튼을 누르면 미리보기가 표시됩니다.
- `생성 후 저장`을 누르면 PNG 파일로 저장할 위치를 선택할 수 있습니다.

참고:
- `tkinter`는 표준 라이브러리로 대부분의 Python 설치에 포함되어 있습니다. 만약 없다면 운영체제에 맞게 Tk를 설치하세요.
