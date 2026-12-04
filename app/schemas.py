# =====================================================================
#  ③ schemas.py — Pydantic 모델 (요청 검증 / 응답 형식) 데이터 형식 정하기
# =====================================================================
#  v1 STEP 4의 모델 4개를 그대로 옮기고, MessageOut을 새로 만듭니다.
# =====================================================================
from datetime import datetime

from pydantic import BaseModel, Field

PHONE_PATTERN = r"^010-\d{4}-\d{4}$"


class UserCreate(BaseModel):  # table 형태로 매칭해서 base모델로 사용하겠다
    # TODO 4-1: 회원가입 요청 모델
    #   name     : str, 필수, 1~50자          Field(..., min_length=1, max_length=50)
    #   phone    : str, 필수, PHONE_PATTERN    Field(..., pattern=PHONE_PATTERN)
    #   password : str, 필수, 8~20자
    name: str = Field(..., min_length=1, max_length=50, examples=["홍길동"])
    phone: str = Field(..., pattern=PHONE_PATTERN, examples=["010-1234-5678"])
    password: str = Field(..., min_length=8, max_length=20, examples=["pass1234"])


class UserOut(BaseModel):
    # TODO 4-2: 응답 모델 — id(int), name(str), phone(str), created_at(datetime)
    #   ※ password는 넣지 않습니다! → response_model로 쓰면 응답에서 자동으로 빠짐
    id: int
    name: str
    phone: str
    created_at: datetime


class PasswordUpdate(BaseModel):
    # TODO 4-3: current_password(str), new_password(str, 8~20자)
    current_password: str
    new_password: str = Field(..., min_length=8, max_length=20)


class UserDelete(BaseModel):
    # TODO 4-4: password(str)  ← 탈퇴 전 본인 확인용
    password: str


class MessageOut(BaseModel):
    # TODO 3-5: message(str) — 수정·탈퇴 API의 응답 모델로 사용
    message: str
