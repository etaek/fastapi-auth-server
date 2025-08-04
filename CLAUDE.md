# Development Rules for FastAPI Authentication Server

## Project Overview
이 프로젝트는 이메일과 비밀번호를 이용한 간단한 회원가입 및 로그인 기능을 제공하는 FastAPI 기반 API 서버입니다.

## Architecture Guidelines

### 1. Code Structure
- **Single File Architecture**: 개발 단계에서는 `main.py` 하나의 파일에 모든 API 로직을 구현합니다.
- **Modular Functions**: 각 기능별로 명확하게 분리된 함수를 작성합니다.
- **Type Hints**: 모든 함수와 변수에 적절한 타입 힌트를 사용합니다.

### 2. Security Best Practices
- **Password Hashing**: bcrypt를 사용하여 비밀번호를 해시화합니다.
- **JWT Tokens**: 인증에는 JWT 토큰을 사용하며, 적절한 만료 시간을 설정합니다.
- **Input Validation**: Pydantic 모델을 사용하여 입력 데이터를 검증합니다.
- **Error Handling**: 보안에 민감한 정보가 노출되지 않도록 적절한 에러 메시지를 사용합니다.

### 3. API Design Principles
- **RESTful Design**: REST API 설계 원칙을 따릅니다.
- **HTTP Status Codes**: 적절한 HTTP 상태 코드를 사용합니다.
- **Response Models**: 일관된 응답 형식을 유지합니다.
- **Documentation**: FastAPI의 자동 문서 생성 기능을 활용합니다.

## Development Rules

### 1. Code Quality
- **Korean Comments**: 코드 내 주석은 한국어로 작성합니다.
- **English Variables**: 변수명과 함수명은 영어로 작성합니다.
- **Consistent Naming**: 일관된 네이밍 컨벤션을 사용합니다.
- **Clean Code**: 읽기 쉽고 유지보수가 용이한 코드를 작성합니다.

### 2. Testing
- **Unit Tests**: 각 엔드포인트에 대한 단위 테스트를 작성합니다.
- **Test Coverage**: 주요 기능에 대한 테스트 커버리지를 확보합니다.
- **Error Cases**: 성공 케이스뿐만 아니라 에러 케이스도 테스트합니다.

### 3. Data Storage
- **Memory Storage**: 개발 단계에서는 메모리 기반 저장소를 사용합니다.
- **No Database**: 복잡성을 줄이기 위해 데이터베이스는 사용하지 않습니다.
- **Simple Models**: 필요한 최소한의 데이터 모델만 사용합니다.

## Implementation Requirements

### 1. Required Endpoints
- `POST /register`: 회원가입
- `POST /login`: 로그인 (JWT 토큰 발급)
- `GET /me`: 현재 사용자 정보 조회 (보호된 엔드포인트)

### 2. Required Dependencies
- fastapi: 웹 프레임워크
- uvicorn: ASGI 서버
- bcrypt: 비밀번호 해시화
- PyJWT: JWT 토큰 처리
- python-multipart: 폼 데이터 처리

### 3. Security Features
- 비밀번호 bcrypt 해시화
- JWT 토큰 기반 인증
- 이메일 중복 검사
- 토큰 만료 시간 설정

## Deployment Guidelines

### 1. Local Development
- `python main.py` 또는 `uvicorn main:app --reload`로 실행
- 포트 8000에서 서버 실행
- 자동 리로드 기능 활용

### 2. Environment Configuration
- 개발 환경에서는 하드코딩된 설정 사용
- 프로덕션 환경에서는 환경 변수 사용 권장

### 3. Documentation
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- API 문서는 자동으로 생성됨

## Maintenance Rules

### 1. Code Updates
- 기능 추가 시 기존 API 호환성 유지
- 새로운 엔드포인트 추가 시 적절한 테스트 작성
- 보안 관련 변경사항은 특히 주의깊게 검토

### 2. Error Handling
- 사용자 친화적인 에러 메시지 제공
- 로그인 실패 시 구체적인 실패 이유 노출 금지
- 적절한 HTTP 상태 코드 사용

### 3. Performance
- 메모리 사용량 모니터링
- 토큰 검증 성능 최적화
- 불필요한 연산 최소화

이 규칙들을 따라 개발하여 안전하고 효율적인 인증 서버를 구축하세요.
