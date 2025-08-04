"""
FastAPI Authentication Server 테스트
"""

import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    """루트 엔드포인트 테스트"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "FastAPI Authentication Server"}

def test_register_user():
    """회원가입 테스트"""
    response = client.post(
        "/register",
        json={"email": "test@example.com", "password": "testpassword"}
    )
    assert response.status_code == 200
    assert response.json() == {"email": "test@example.com"}

def test_register_duplicate_email():
    """중복 이메일 회원가입 테스트"""
    # 첫 번째 회원가입
    client.post(
        "/register",
        json={"email": "duplicate@example.com", "password": "password1"}
    )
    
    # 중복 이메일로 두 번째 회원가입 시도
    response = client.post(
        "/register",
        json={"email": "duplicate@example.com", "password": "password2"}
    )
    assert response.status_code == 400
    assert "Email already registered" in response.json()["detail"]

def test_login_success():
    """로그인 성공 테스트"""
    # 회원가입
    client.post(
        "/register",
        json={"email": "login@example.com", "password": "loginpassword"}
    )
    
    # 로그인
    response = client.post(
        "/login",
        json={"email": "login@example.com", "password": "loginpassword"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"

def test_login_wrong_password():
    """잘못된 비밀번호 로그인 테스트"""
    # 회원가입
    client.post(
        "/register",
        json={"email": "wrong@example.com", "password": "correctpassword"}
    )
    
    # 잘못된 비밀번호로 로그인
    response = client.post(
        "/login",
        json={"email": "wrong@example.com", "password": "wrongpassword"}
    )
    assert response.status_code == 401
    assert "Incorrect email or password" in response.json()["detail"]

def test_protected_endpoint():
    """보호된 엔드포인트 테스트"""
    # 회원가입
    client.post(
        "/register",
        json={"email": "protected@example.com", "password": "protectedpassword"}
    )
    
    # 로그인하여 토큰 획득
    login_response = client.post(
        "/login",
        json={"email": "protected@example.com", "password": "protectedpassword"}
    )
    token = login_response.json()["access_token"]
    
    # 보호된 엔드포인트 접근
    response = client.get(
        "/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json() == {"email": "protected@example.com"}

def test_protected_endpoint_without_token():
    """토큰 없이 보호된 엔드포인트 접근 테스트"""
    response = client.get("/me")
    assert response.status_code == 403

def test_protected_endpoint_invalid_token():
    """잘못된 토큰으로 보호된 엔드포인트 접근 테스트"""
    response = client.get(
        "/me",
        headers={"Authorization": "Bearer invalid_token"}
    )
    assert response.status_code == 401
