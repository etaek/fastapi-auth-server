# API Documentation

## FastAPI Authentication Server API

이 문서는 FastAPI 기반 인증 서버의 API 엔드포인트에 대한 상세한 설명을 제공합니다.

## Base URL
```
http://localhost:8000
```

## Authentication
이 API는 JWT (JSON Web Token) 기반 인증을 사용합니다. 보호된 엔드포인트에 접근하려면 Authorization 헤더에 Bearer 토큰을 포함해야 합니다.

```
Authorization: Bearer <your_jwt_token>
```

## Endpoints

### 1. Root Endpoint
**GET** `/`

서버 상태를 확인하는 기본 엔드포인트입니다.

**Response:**
```json
{
  "message": "FastAPI Authentication Server"
}
```

### 2. User Registration
**POST** `/register`

새로운 사용자 계정을 생성합니다.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "your_secure_password"
}
```

**Success Response (200):**
```json
{
  "email": "user@example.com"
}
```

**Error Responses:**
- **400 Bad Request**: 이메일이 이미 등록된 경우
  ```json
  {
    "detail": "Email already registered"
  }
  ```

### 3. User Login
**POST** `/login`

사용자 인증 후 JWT 토큰을 발급합니다.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "your_secure_password"
}
```

**Success Response (200):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Error Responses:**
- **401 Unauthorized**: 잘못된 이메일 또는 비밀번호
  ```json
  {
    "detail": "Incorrect email or password"
  }
  ```

### 4. Get Current User
**GET** `/me`

현재 인증된 사용자의 정보를 조회합니다. (보호된 엔드포인트)

**Headers:**
```
Authorization: Bearer <your_jwt_token>
```

**Success Response (200):**
```json
{
  "email": "user@example.com"
}
```

**Error Responses:**
- **401 Unauthorized**: 유효하지 않은 토큰
  ```json
  {
    "detail": "Invalid authentication credentials"
  }
  ```
- **403 Forbidden**: 토큰이 제공되지 않음
- **404 Not Found**: 사용자를 찾을 수 없음
  ```json
  {
    "detail": "User not found"
  }
  ```

## Data Models

### UserRegister
```json
{
  "email": "string",
  "password": "string"
}
```

### UserLogin
```json
{
  "email": "string",
  "password": "string"
}
```

### Token
```json
{
  "access_token": "string",
  "token_type": "string"
}
```

### UserResponse
```json
{
  "email": "string"
}
```

## Error Handling

API는 표준 HTTP 상태 코드를 사용하며, 오류 발생 시 다음 형식으로 응답합니다:

```json
{
  "detail": "Error message description"
}
```

## Security Considerations

1. **비밀번호 해시화**: 모든 비밀번호는 bcrypt를 사용하여 해시화됩니다.
2. **JWT 토큰**: 토큰은 30분 후 만료됩니다.
3. **HTTPS**: 프로덕션 환경에서는 반드시 HTTPS를 사용해야 합니다.
4. **Secret Key**: 프로덕션 환경에서는 강력한 시크릿 키를 사용해야 합니다.

## Interactive Documentation

FastAPI는 자동으로 대화형 API 문서를 생성합니다:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
