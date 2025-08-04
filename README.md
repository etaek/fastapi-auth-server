# FastAPI Authentication Server

이메일과 비밀번호를 이용한 간단한 회원가입 및 로그인 기능을 제공하는 FastAPI 기반 API 서버입니다.

## 주요 기능

- **회원가입**: 이메일과 비밀번호로 새 계정 생성
- **로그인**: JWT 토큰 기반 인증
- **보호된 엔드포인트**: 토큰 검증을 통한 사용자 정보 조회
- **비밀번호 보안**: bcrypt를 사용한 해시 처리

## API 엔드포인트

### 1. 회원가입
- **URL**: `POST /register`
- **Body**:
  ```json
  {
    "email": "user@example.com",
    "password": "your_password"
  }
  ```

### 2. 로그인
- **URL**: `POST /login`
- **Body**:
  ```json
  {
    "email": "user@example.com",
    "password": "your_password"
  }
  ```
- **Response**:
  ```json
  {
    "access_token": "jwt_token_here",
    "token_type": "bearer"
  }
  ```

### 3. 사용자 정보 조회
- **URL**: `GET /me`
- **Headers**: `Authorization: Bearer <jwt_token>`
- **Response**:
  ```json
  {
    "email": "user@example.com"
  }
  ```

## 설치 및 실행

1. 의존성 설치:
   ```bash
   pip install -r requirements.txt
   ```

2. 서버 실행:
   ```bash
   python main.py
   ```
   또는
   ```bash
   uvicorn main:app --reload
   ```

3. API 문서 확인:
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## 기술 스택

- **FastAPI**: 웹 프레임워크
- **Uvicorn**: ASGI 서버
- **bcrypt**: 비밀번호 해시화
- **PyJWT**: JWT 토큰 처리
- **Pydantic**: 데이터 검증

## 주의사항

- 이 프로젝트는 개발용으로 메모리에 사용자 데이터를 저장합니다.
- 프로덕션 환경에서는 실제 데이터베이스를 사용하고 SECRET_KEY를 변경해야 합니다.
