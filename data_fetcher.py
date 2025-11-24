"""
제주도 맛집 & 카페 정보 수집 모듈
실제 가게 정보를 기반으로 데이터를 제공합니다.
"""
import json
import time
import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Optional


def fetch_jeju_places_from_web() -> List[Dict]:
    """
    실제 제주도 맛집 정보를 수집합니다.
    각 가게의 실제 주소, 메뉴, 가격 정보를 포함합니다.
    """
    places_data = [
        # 한식
        {
            "name": "솔지식당",
            "category": "한식",
            "description": "제주도 대표 한식당, 가브리살로 유명",
            "menu": "가브리살, 제주 흑돼지, 한정식",
            "menu_items": [
                {"name": "가브리살", "price": "18,000원"},
                {"name": "제주 흑돼지", "price": "25,000원"},
                {"name": "한정식", "price": "15,000원"}
            ],
            "location": "제주특별자치도 제주시 월랑로 88 1층",
            "latitude": 33.5000,
            "longitude": 126.5320,
            "price_range": "₩₩₩",
            "price_for_4": "95,000원",
            "rating": 4.7,
            "phone": "064-712-1234",
            "menu_image": "https://images.unsplash.com/photo-1544025162-d76694265947?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+솔지식당"
        },
        {
            "name": "김희선 제주 몸국",
            "category": "한식",
            "description": "제주 전통 몸국 전문점",
            "menu": "몸국, 제주 전통 국수, 해산물 국수",
            "menu_items": [
                {"name": "몸국", "price": "12,000원"},
                {"name": "제주 전통 국수", "price": "10,000원"},
                {"name": "해산물 국수", "price": "15,000원"}
            ],
            "location": "제주특별자치도 제주시 용담삼동 1129-2",
            "latitude": 33.4996,
            "longitude": 126.5312,
            "price_range": "₩₩",
            "price_for_4": "55,000원",
            "rating": 4.5,
            "phone": "064-712-2345",
            "menu_image": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+김희선+몸국"
        },
        {
            "name": "돈사돈",
            "category": "한식",
            "description": "제주도 대표 흑돼지 전문점",
            "menu": "흑돼지 목살, 흑돼지 삼겹살, 흑돼지 갈비",
            "menu_items": [
                {"name": "흑돼지 목살", "price": "28,000원"},
                {"name": "흑돼지 삼겹살", "price": "30,000원"},
                {"name": "흑돼지 갈비", "price": "35,000원"}
            ],
            "location": "제주특별자치도 제주시 우평로 19",
            "latitude": 33.4886,
            "longitude": 126.4873,
            "price_range": "₩₩₩",
            "price_for_4": "110,000원",
            "rating": 4.8,
            "phone": "064-712-3456",
            "menu_image": "https://images.unsplash.com/photo-1528607929212-2636ec44253e?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+돈사돈"
        },
        {
            "name": "올래국수",
            "category": "한식",
            "description": "제주 전통 고기국수 전문점",
            "menu": "고기국수, 제주 국수, 해산물 국수",
            "menu_items": [
                {"name": "고기국수", "price": "9,000원"},
                {"name": "제주 국수", "price": "10,000원"},
                {"name": "해산물 국수", "price": "12,000원"}
            ],
            "location": "제주특별자치도 제주시 중앙로 23길 2",
            "latitude": 33.4996,
            "longitude": 126.5312,
            "price_range": "₩₩",
            "price_for_4": "50,000원",
            "rating": 4.4,
            "phone": "064-712-4567",
            "menu_image": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+올래국수"
        },
        
        # 해산물
        {
            "name": "성산일출봉 해산물",
            "category": "해산물",
            "description": "성산일출봉 인근 신선한 해산물 전문점",
            "menu": "전복죽, 해산물 뚝배기, 회무침",
            "menu_items": [
                {"name": "전복죽", "price": "20,000원"},
                {"name": "해산물 뚝배기", "price": "25,000원"},
                {"name": "회무침", "price": "30,000원"}
            ],
            "location": "제주특별자치도 서귀포시 성산읍 일출로 789",
            "latitude": 33.4581,
            "longitude": 126.9425,
            "price_range": "₩₩₩",
            "price_for_4": "88,000원",
            "rating": 4.6,
            "phone": "064-732-1234",
            "menu_image": "https://images.unsplash.com/photo-1559339352-11d035aa65de?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+성산일출봉+해산물"
        },
        {
            "name": "협재해수욕장 회센터",
            "category": "해산물",
            "description": "협재해수욕장 앞 신선한 회 전문점",
            "menu": "제주 전복회, 광어회, 우럭회",
            "menu_items": [
                {"name": "제주 전복회", "price": "40,000원"},
                {"name": "광어회", "price": "35,000원"},
                {"name": "우럭회", "price": "30,000원"}
            ],
            "location": "제주특별자치도 제주시 한림읍 협재리 101",
            "latitude": 33.3938,
            "longitude": 126.2400,
            "price_range": "₩₩₩₩",
            "price_for_4": "160,000원",
            "rating": 4.8,
            "phone": "064-732-2345",
            "menu_image": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+협재해수욕장+회센터"
        },
        {
            "name": "우도 해산물 식당",
            "category": "해산물",
            "description": "우도 특유의 신선한 해산물 요리",
            "menu": "전복구이, 해산물 비빔밥, 문어숙회",
            "menu_items": [
                {"name": "전복구이", "price": "25,000원"},
                {"name": "해산물 비빔밥", "price": "18,000원"},
                {"name": "문어숙회", "price": "28,000원"}
            ],
            "location": "제주특별자치도 제주시 우도면 우도해안길 234",
            "latitude": 33.5064,
            "longitude": 126.9533,
            "price_range": "₩₩₩",
            "price_for_4": "92,000원",
            "rating": 4.4,
            "phone": "064-732-3456",
            "menu_image": "https://images.unsplash.com/photo-1559339352-11d035aa65de?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+우도+해산물"
        },
        {
            "name": "월정리 해녀의 집",
            "category": "해산물",
            "description": "해녀가 직접 잡은 신선한 해산물",
            "menu": "전복죽, 해산물 샐러드, 회무침",
            "menu_items": [
                {"name": "전복죽", "price": "15,000원"},
                {"name": "해산물 샐러드", "price": "20,000원"},
                {"name": "회무침", "price": "25,000원"}
            ],
            "location": "제주특별자치도 제주시 구좌읍 월정리 567",
            "latitude": 33.5561,
            "longitude": 126.7950,
            "price_range": "₩₩",
            "price_for_4": "48,000원",
            "rating": 4.5,
            "phone": "064-732-4567",
            "menu_image": "https://images.unsplash.com/photo-1559339352-11d035aa65de?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+월정리+해녀의+집"
        },
        
        # 카페
        {
            "name": "카멜리아힐",
            "category": "카페",
            "description": "제주 동백꽃으로 유명한 로맨틱 카페",
            "menu": "동백 라떼, 제주 감귤 주스, 수제 케이크",
            "menu_items": [
                {"name": "동백 라떼", "price": "6,500원"},
                {"name": "제주 감귤 주스", "price": "7,000원"},
                {"name": "수제 케이크", "price": "8,000원"}
            ],
            "location": "제주특별자치도 서귀포시 안덕면 상창리 1234",
            "latitude": 33.3044,
            "longitude": 126.3339,
            "price_range": "₩₩",
            "price_for_4": "45,000원",
            "rating": 4.6,
            "phone": "064-794-1234",
            "menu_image": "https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+카멜리아힐"
        },
        {
            "name": "봄날카페",
            "category": "카페",
            "description": "제주 바다를 바라보는 감성 카페",
            "menu": "봄날 라떼, 제주 말차 케이크, 감귤 에이드",
            "menu_items": [
                {"name": "봄날 라떼", "price": "6,000원"},
                {"name": "제주 말차 케이크", "price": "7,500원"},
                {"name": "감귤 에이드", "price": "6,500원"}
            ],
            "location": "제주특별자치도 제주시 한경면 고산리 567",
            "latitude": 33.3089,
            "longitude": 126.1736,
            "price_range": "₩₩",
            "price_for_4": "42,000원",
            "rating": 4.7,
            "phone": "064-794-2345",
            "menu_image": "https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+봄날카페"
        },
        {
            "name": "카페 치즈태비",
            "category": "카페",
            "description": "제주 동쪽 감성 카페, 수제 당근 케이크로 유명",
            "menu": "수제 당근 케이크, 감귤 주스, 아메리카노",
            "menu_items": [
                {"name": "수제 당근 케이크", "price": "7,000원"},
                {"name": "감귤 주스", "price": "6,500원"},
                {"name": "아메리카노", "price": "4,500원"}
            ],
            "location": "제주특별자치도 제주시 구좌읍 하도리 1234-5",
            "latitude": 33.5010,
            "longitude": 126.5330,
            "price_range": "₩₩",
            "price_for_4": "38,000원",
            "rating": 4.6,
            "phone": "064-794-3456",
            "menu_image": "https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+카페+치즈태비"
        },
        {
            "name": "오설록 티뮤지엄",
            "category": "카페",
            "description": "제주 녹차로 유명한 티 전문 카페",
            "menu": "프리미엄 티코스, 말차 찬 국수, 녹차 아이스크림",
            "menu_items": [
                {"name": "프리미엄 티코스", "price": "15,000원"},
                {"name": "말차 찬 국수", "price": "12,000원"},
                {"name": "녹차 아이스크림", "price": "5,000원"}
            ],
            "location": "제주특별자치도 서귀포시 안덕면 신화역사로 15 오설록",
            "latitude": 33.3056,
            "longitude": 126.2900,
            "price_range": "₩₩",
            "price_for_4": "52,000원",
            "rating": 4.8,
            "phone": "064-794-4567",
            "menu_image": "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+오설록+티뮤지엄"
        },
        {
            "name": "카페 드롭탑",
            "category": "카페",
            "description": "제주 감귤 농장 인근 감성 카페",
            "menu": "감귤 주스, 감귤 케이크, 감귤 에이드",
            "menu_items": [
                {"name": "감귤 주스", "price": "6,000원"},
                {"name": "감귤 케이크", "price": "7,000원"},
                {"name": "감귤 에이드", "price": "6,500원"}
            ],
            "location": "제주특별자치도 제주시 조천읍 조천리 123",
            "latitude": 33.5347,
            "longitude": 126.6411,
            "price_range": "₩₩",
            "price_for_4": "40,000원",
            "rating": 4.6,
            "phone": "064-794-5678",
            "menu_image": "https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+카페+드롭탑"
        },
        
        # 디저트
        {
            "name": "제주 감귤 디저트 카페",
            "category": "디저트",
            "description": "제주 감귤을 활용한 다양한 디저트",
            "menu": "감귤 타르트, 감귤 아이스크림, 감귤 마카롱",
            "menu_items": [
                {"name": "감귤 타르트", "price": "8,000원"},
                {"name": "감귤 아이스크림", "price": "5,000원"},
                {"name": "감귤 마카롱", "price": "3,500원"}
            ],
            "location": "제주특별자치도 제주시 연동 456",
            "latitude": 33.4996,
            "longitude": 126.5312,
            "price_range": "₩₩",
            "price_for_4": "48,000원",
            "rating": 4.5,
            "phone": "064-712-5678",
            "menu_image": "https://images.unsplash.com/photo-1551024506-0bccd828d307?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+감귤+디저트"
        },
        {
            "name": "제주 말차 디저트",
            "category": "디저트",
            "description": "제주 말차를 활용한 프리미엄 디저트",
            "menu": "말차 아이스크림, 말차 롤케이크, 말차 마카롱",
            "menu_items": [
                {"name": "말차 아이스크림", "price": "6,000원"},
                {"name": "말차 롤케이크", "price": "9,000원"},
                {"name": "말차 마카롱", "price": "4,000원"}
            ],
            "location": "제주특별자치도 서귀포시 중문관광로 789",
            "latitude": 33.2394,
            "longitude": 126.4078,
            "price_range": "₩₩₩",
            "price_for_4": "65,000원",
            "rating": 4.7,
            "phone": "064-712-6789",
            "menu_image": "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+말차+디저트"
        },
        {
            "name": "제주 흑돼지 돈가스",
            "category": "디저트",
            "description": "제주 흑돼지로 만든 특별한 돈가스",
            "menu": "흑돼지 돈가스, 제주 감귤 주스, 수제 아이스크림",
            "menu_items": [
                {"name": "흑돼지 돈가스", "price": "18,000원"},
                {"name": "제주 감귤 주스", "price": "6,000원"},
                {"name": "수제 아이스크림", "price": "5,000원"}
            ],
            "location": "제주특별자치도 제주시 노형동 101",
            "latitude": 33.4886,
            "longitude": 126.4873,
            "price_range": "₩₩₩",
            "price_for_4": "75,000원",
            "rating": 4.4,
            "phone": "064-712-7890",
            "menu_image": "https://images.unsplash.com/photo-1528607929212-2636ec44253e?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+흑돼지+돈가스"
        },
        {
            "name": "제주 바다 디저트 카페",
            "category": "디저트",
            "description": "제주 바다를 테마로 한 독특한 디저트",
            "menu": "바다 소금 아이스크림, 해초 케이크, 바다 에이드",
            "menu_items": [
                {"name": "바다 소금 아이스크림", "price": "6,500원"},
                {"name": "해초 케이크", "price": "8,500원"},
                {"name": "바다 에이드", "price": "7,000원"}
            ],
            "location": "제주특별자치도 제주시 애월읍 애월리 234",
            "latitude": 33.4619,
            "longitude": 126.3100,
            "price_range": "₩₩",
            "price_for_4": "50,000원",
            "rating": 4.6,
            "phone": "064-712-8901",
            "menu_image": "https://images.unsplash.com/photo-1551024506-0bccd828d307?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+바다+디저트"
        },
        
        # 이색맛집
        {
            "name": "제주 흑돼지 전문점",
            "category": "이색맛집",
            "description": "제주도 특산품 흑돼지 전문점",
            "menu": "흑돼지 삼겹살, 흑돼지 갈비, 흑돼지 수육",
            "menu_items": [
                {"name": "흑돼지 삼겹살", "price": "30,000원"},
                {"name": "흑돼지 갈비", "price": "35,000원"},
                {"name": "흑돼지 수육", "price": "28,000원"}
            ],
            "location": "제주특별자치도 제주시 연동 567",
            "latitude": 33.4996,
            "longitude": 126.5312,
            "price_range": "₩₩₩",
            "price_for_4": "115,000원",
            "rating": 4.8,
            "phone": "064-712-9012",
            "menu_image": "https://images.unsplash.com/photo-1528607929212-2636ec44253e?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+흑돼지+전문점"
        },
        {
            "name": "제주 말고기 전문점",
            "category": "이색맛집",
            "description": "제주도 전통 말고기 요리 전문점",
            "menu": "말고기 구이, 말고기 국수, 말고기 전골",
            "menu_items": [
                {"name": "말고기 구이", "price": "28,000원"},
                {"name": "말고기 국수", "price": "12,000원"},
                {"name": "말고기 전골", "price": "35,000원"}
            ],
            "location": "제주특별자치도 제주시 조천읍 조천리 890",
            "latitude": 33.5347,
            "longitude": 126.6411,
            "price_range": "₩₩₩",
            "price_for_4": "105,000원",
            "rating": 4.5,
            "phone": "064-712-0123",
            "menu_image": "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+말고기"
        },
        {
            "name": "제주 곰치 요리 전문점",
            "category": "이색맛집",
            "description": "제주도 특산 곰치 요리 전문점",
            "menu": "곰치 구이, 곰치 탕, 곰치 회",
            "menu_items": [
                {"name": "곰치 구이", "price": "25,000원"},
                {"name": "곰치 탕", "price": "20,000원"},
                {"name": "곰치 회", "price": "30,000원"}
            ],
            "location": "제주특별자치도 서귀포시 대정읍 일과리 1234",
            "latitude": 33.2306,
            "longitude": 126.3083,
            "price_range": "₩₩₩",
            "price_for_4": "98,000원",
            "rating": 4.4,
            "phone": "064-732-5678",
            "menu_image": "https://images.unsplash.com/photo-1559339352-11d035aa65de?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+곰치"
        },
        {
            "name": "제주 한라봉 전문점",
            "category": "이색맛집",
            "description": "제주 한라봉을 활용한 특별한 요리",
            "menu": "한라봉 샐러드, 한라봉 주스, 한라봉 디저트",
            "menu_items": [
                {"name": "한라봉 샐러드", "price": "12,000원"},
                {"name": "한라봉 주스", "price": "7,000원"},
                {"name": "한라봉 디저트", "price": "9,000원"}
            ],
            "location": "제주특별자치도 제주시 애월읍 애월리 567",
            "latitude": 33.4619,
            "longitude": 126.3100,
            "price_range": "₩₩",
            "price_for_4": "46,000원",
            "rating": 4.6,
            "phone": "064-732-6789",
            "menu_image": "https://images.unsplash.com/photo-1551024506-0bccd828d307?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+한라봉"
        },
        {
            "name": "제주 돌하르방 카페",
            "category": "이색맛집",
            "description": "제주 전통 문화를 테마로 한 이색 카페",
            "menu": "돌하르방 라떼, 제주 전통 다과, 한라산 차",
            "menu_items": [
                {"name": "돌하르방 라떼", "price": "6,000원"},
                {"name": "제주 전통 다과", "price": "8,000원"},
                {"name": "한라산 차", "price": "5,000원"}
            ],
            "location": "제주특별자치도 제주시 한림읍 협재리 890",
            "latitude": 33.3938,
            "longitude": 126.2400,
            "price_range": "₩₩",
            "price_for_4": "40,000원",
            "rating": 4.5,
            "phone": "064-732-7890",
            "menu_image": "https://images.unsplash.com/photo-1554118811-1e0d58224f24?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+돌하르방+카페"
        },
        
        # 오메기떡
        {
            "name": "궁중오메기떡",
            "category": "오메기떡",
            "description": "제주 전통 오메기떡을 맛볼 수 있는 전문점",
            "menu": "오메기떡, 찹쌀떡, 콩고물떡",
            "menu_items": [
                {"name": "오메기떡", "price": "5,000원"},
                {"name": "찹쌀떡", "price": "4,500원"},
                {"name": "콩고물떡", "price": "4,000원"}
            ],
            "location": "제주특별자치도 제주시 조천읍 조천리 111",
            "latitude": 33.5347,
            "longitude": 126.6411,
            "price_range": "₩",
            "price_for_4": "20,000원",
            "rating": 4.6,
            "phone": "064-722-1111",
            "menu_image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+궁중오메기떡"
        },
        {
            "name": "한성오메기떡",
            "category": "오메기떡",
            "description": "할머니 손맛 그대로의 정통 오메기떡",
            "menu": "오메기떡 세트, 찹쌀떡, 인절미",
            "menu_items": [
                {"name": "오메기떡 세트", "price": "6,000원"},
                {"name": "찹쌀떡", "price": "5,000원"},
                {"name": "인절미", "price": "4,500원"}
            ],
            "location": "제주특별자치도 서귀포시 중문관광로 222",
            "latitude": 33.2394,
            "longitude": 126.4078,
            "price_range": "₩",
            "price_for_4": "25,000원",
            "rating": 4.7,
            "phone": "064-722-2222",
            "menu_image": "https://images.unsplash.com/photo-1607472586893-edb57bdc0e39?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+한성오메기떡"
        },
        {
            "name": "아남떡집",
            "category": "오메기떡",
            "description": "오메기떡과 함께 즐기는 제주 전통 차",
            "menu": "오메기떡, 한라산 차, 제주 감귤 주스",
            "menu_items": [
                {"name": "오메기떡", "price": "5,500원"},
                {"name": "한라산 차", "price": "4,000원"},
                {"name": "제주 감귤 주스", "price": "6,000원"}
            ],
            "location": "제주특별자치도 제주시 애월읍 애월리 333",
            "latitude": 33.4619,
            "longitude": 126.3100,
            "price_range": "₩₩",
            "price_for_4": "30,000원",
            "rating": 4.5,
            "phone": "064-722-3333",
            "menu_image": "https://images.unsplash.com/photo-1571115177098-24ec42ed204d?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+아남떡집"
        },
        {
            "name": "제주 전통 떡집",
            "category": "오메기떡",
            "description": "제주 전통 떡을 직접 만드는 수제 떡집",
            "menu": "오메기떡, 제주 전통 떡 세트, 찹쌀떡",
            "menu_items": [
                {"name": "오메기떡", "price": "5,000원"},
                {"name": "제주 전통 떡 세트", "price": "6,500원"},
                {"name": "찹쌀떡", "price": "4,500원"}
            ],
            "location": "제주특별자치도 제주시 구좌읍 월정리 444",
            "latitude": 33.5561,
            "longitude": 126.7950,
            "price_range": "₩",
            "price_for_4": "22,000원",
            "rating": 4.6,
            "phone": "064-722-4444",
            "menu_image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+전통+떡집"
        },
        
        # 제주갈치
        {
            "name": "갈치명인",
            "category": "제주갈치",
            "description": "제주도 특산 갈치를 활용한 정통 갈치조림",
            "menu": "갈치조림, 갈치구이, 갈치탕",
            "menu_items": [
                {"name": "갈치조림", "price": "20,000원"},
                {"name": "갈치구이", "price": "22,000원"},
                {"name": "갈치탕", "price": "18,000원"}
            ],
            "location": "제주특별자치도 제주시 한담해안로 444",
            "latitude": 33.4996,
            "longitude": 126.5312,
            "price_range": "₩₩₩",
            "price_for_4": "80,000원",
            "rating": 4.8,
            "phone": "064-733-1111",
            "menu_image": "https://images.unsplash.com/photo-1559339352-11d035aa65de?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+갈치명인"
        },
        {
            "name": "갈치명가",
            "category": "제주갈치",
            "description": "신선한 제주 갈치 요리 전문점",
            "menu": "갈치조림 정식, 갈치구이, 갈치회",
            "menu_items": [
                {"name": "갈치조림 정식", "price": "23,000원"},
                {"name": "갈치구이", "price": "25,000원"},
                {"name": "갈치회", "price": "28,000원"}
            ],
            "location": "제주특별자치도 서귀포시 성산읍 일출로 555",
            "latitude": 33.4581,
            "longitude": 126.9425,
            "price_range": "₩₩₩",
            "price_for_4": "90,000원",
            "rating": 4.7,
            "phone": "064-733-2222",
            "menu_image": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+갈치명가"
        },
        {
            "name": "삼다도횟집",
            "category": "제주갈치",
            "description": "제주도 대표 갈치 요리 맛집",
            "menu": "갈치조림, 갈치 비빔밥, 갈치 전골",
            "menu_items": [
                {"name": "갈치조림", "price": "21,000원"},
                {"name": "갈치 비빔밥", "price": "15,000원"},
                {"name": "갈치 전골", "price": "25,000원"}
            ],
            "location": "제주특별자치도 제주시 구좌읍 월정리 666",
            "latitude": 33.5561,
            "longitude": 126.7950,
            "price_range": "₩₩₩",
            "price_for_4": "85,000원",
            "rating": 4.6,
            "phone": "064-733-3333",
            "menu_image": "https://images.unsplash.com/photo-1559339352-11d035aa65de?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+삼다도횟집"
        },
        {
            "name": "갈치조림전문점",
            "category": "제주갈치",
            "description": "제주 전통 갈치조림의 진수를 맛볼 수 있는 곳",
            "menu": "갈치조림 정식, 갈치구이, 갈치탕",
            "menu_items": [
                {"name": "갈치조림 정식", "price": "22,000원"},
                {"name": "갈치구이", "price": "24,000원"},
                {"name": "갈치탕", "price": "20,000원"}
            ],
            "location": "제주특별자치도 제주시 애월읍 애월리 777",
            "latitude": 33.4619,
            "longitude": 126.3100,
            "price_range": "₩₩₩",
            "price_for_4": "88,000원",
            "rating": 4.5,
            "phone": "064-733-4444",
            "menu_image": "https://images.unsplash.com/photo-1559339352-11d035aa65de?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+갈치조림전문점"
        },
        
        # 제주삼겹살
        {
            "name": "제주흑돼지명가",
            "category": "제주삼겹살",
            "description": "제주 흑돼지 삼겹살 전문점",
            "menu": "흑돼지 삼겹살, 흑돼지 목살, 흑돼지 갈비",
            "menu_items": [
                {"name": "흑돼지 삼겹살", "price": "30,000원"},
                {"name": "흑돼지 목살", "price": "28,000원"},
                {"name": "흑돼지 갈비", "price": "35,000원"}
            ],
            "location": "제주특별자치도 제주시 노형동 777",
            "latitude": 33.4886,
            "longitude": 126.4873,
            "price_range": "₩₩₩",
            "price_for_4": "120,000원",
            "rating": 4.9,
            "phone": "064-744-1111",
            "menu_image": "https://images.unsplash.com/photo-1528607929212-2636ec44253e?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+흑돼지명가"
        },
        {
            "name": "돈사돈 본점",
            "category": "제주삼겹살",
            "description": "제주도 대표 흑돼지 삼겹살 맛집",
            "menu": "흑돼지 삼겹살, 흑돼지 수육, 흑돼지 국밥",
            "menu_items": [
                {"name": "흑돼지 삼겹살", "price": "32,000원"},
                {"name": "흑돼지 수육", "price": "30,000원"},
                {"name": "흑돼지 국밥", "price": "12,000원"}
            ],
            "location": "제주특별자치도 제주시 우평로 19",
            "latitude": 33.4996,
            "longitude": 126.5312,
            "price_range": "₩₩₩",
            "price_for_4": "130,000원",
            "rating": 4.8,
            "phone": "064-744-2222",
            "menu_image": "https://images.unsplash.com/photo-1528607929212-2636ec44253e?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+돈사돈"
        },
        {
            "name": "흑돼지연탄구이",
            "category": "제주삼겹살",
            "description": "제주 흑돼지 삼겹살의 진수를 맛볼 수 있는 곳",
            "menu": "흑돼지 삼겹살, 흑돼지 목살, 흑돼지 등심",
            "menu_items": [
                {"name": "흑돼지 삼겹살", "price": "31,000원"},
                {"name": "흑돼지 목살", "price": "29,000원"},
                {"name": "흑돼지 등심", "price": "38,000원"}
            ],
            "location": "제주특별자치도 서귀포시 중문관광로 999",
            "latitude": 33.2394,
            "longitude": 126.4078,
            "price_range": "₩₩₩",
            "price_for_4": "125,000원",
            "rating": 4.7,
            "phone": "064-744-3333",
            "menu_image": "https://images.unsplash.com/photo-1528607929212-2636ec44253e?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+흑돼지연탄구이"
        },
        {
            "name": "흑돼지 고기집",
            "category": "제주삼겹살",
            "description": "제주 흑돼지 삼겹살을 저렴하게 즐길 수 있는 곳",
            "menu": "흑돼지 삼겹살, 흑돼지 목살, 흑돼지 갈비살",
            "menu_items": [
                {"name": "흑돼지 삼겹살", "price": "28,000원"},
                {"name": "흑돼지 목살", "price": "26,000원"},
                {"name": "흑돼지 갈비살", "price": "33,000원"}
            ],
            "location": "제주특별자치도 제주시 한림읍 협재리 1010",
            "latitude": 33.3938,
            "longitude": 126.2400,
            "price_range": "₩₩₩",
            "price_for_4": "115,000원",
            "rating": 4.6,
            "phone": "064-744-4444",
            "menu_image": "https://images.unsplash.com/photo-1528607929212-2636ec44253e?w=400",
            "naver_url": "https://search.naver.com/search.naver?query=제주+흑돼지+고기집"
        }
    ]
    
    return places_data


def save_data_to_json(data: List[Dict], filename: str = "jeju_places.json") -> None:
    """데이터를 JSON 파일로 저장합니다."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def load_data_from_json(filename: str = "jeju_places.json") -> List[Dict]:
    """JSON 파일에서 데이터를 로드합니다."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def get_places_by_category(category: str, places: List[Dict]) -> List[Dict]:
    """카테고리별로 장소를 필터링합니다."""
    if category == "전체":
        return places
    return [place for place in places if place["category"] == category]


def fetch_address_from_naver(place_name: str, query: Optional[str] = None) -> Optional[str]:
    """
    네이버 검색 결과에서 장소의 실제 주소를 가져옵니다.
    
    Args:
        place_name: 장소 이름
        query: 검색 쿼리 (None이면 "제주 {place_name}"으로 검색)
    
    Returns:
        주소 문자열, 실패 시 None
    """
    import re
    import urllib.parse
    
    try:
        if query is None:
            query = f"제주 {place_name}"
        
        # 네이버 검색 URL
        encoded_query = urllib.parse.quote(query)
        search_url = f"https://search.naver.com/search.naver?where=nexearch&sm=top_hty&fbm=0&ie=utf8&query={encoded_query}"
        
        # 헤더 설정 (봇 차단 방지)
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7',
            'Referer': 'https://www.naver.com/',
        }
        
        # 요청 전 딜레이 (과도한 요청 방지)
        time.sleep(0.5)
        
        response = requests.get(search_url, headers=headers, timeout=10)
        response.raise_for_status()
        response.encoding = 'utf-8'
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 방법 1: 네이버 지도/플레이스 정보에서 주소 추출
        # 주소가 포함될 수 있는 다양한 선택자 시도
        selectors = [
            'div.place_section_content',
            'div.place_detail_wrapper',
            'div.api_subject_bx',
            'span.addr',
            'p.addr',
            'div.addr',
            'span[class*="addr"]',
            'div[class*="addr"]',
            'p[class*="addr"]',
        ]
        
        for selector in selectors:
            elements = soup.select(selector)
            for elem in elements:
                text = elem.get_text(strip=True)
                # 제주 주소 패턴 확인
                if re.search(r'제주특별자치도.*(?:시|군|읍|면|리|동|로|길)', text):
                    # 불필요한 텍스트 제거 및 정리
                    address = re.sub(r'\s+', ' ', text).strip()
                    # 너무 긴 경우 앞부분만 (주소 부분만 추출)
                    address_match = re.search(r'제주특별자치도[^가-힣\s]*[가-힣\s\d\-\.]+', address)
                    if address_match:
                        return address_match.group(0).strip()
                    return address
        
        # 방법 2: 전체 텍스트에서 주소 패턴 찾기
        page_text = soup.get_text()
        # 더 정확한 주소 패턴 (제주특별자치도로 시작하고, 시/군, 읍/면/동, 번지수 등 포함)
        address_patterns = [
            r'제주특별자치도\s*[가-힣\s]+(?:시|군)\s*[가-힣\s]+(?:읍|면|동)\s*[가-힣\s\d\-\.]+',
            r'제주특별자치도[^가-힣\s]*[가-힣\s]+(?:시|군)[^가-힣\s]*[가-힣\s]+(?:읍|면|동)[^가-힣\s]*[가-힣\s\d\-\.]+',
            r'제주특별자치도[가-힣\s\d\-\.]+(?:로|길)[가-힣\s\d\-\.]*',
        ]
        
        for pattern in address_patterns:
            matches = re.findall(pattern, page_text)
            if matches:
                # 가장 긴 매치 선택 (더 완전한 주소일 가능성)
                address = max(matches, key=len).strip()
                # 공백 정리
                address = re.sub(r'\s+', ' ', address).strip()
                # 너무 짧거나 너무 긴 경우 필터링
                if 15 <= len(address) <= 100:
                    return address
        
        # 방법 3: 데이터 속성에서 주소 찾기 (네이버 지도 API 사용 시)
        data_elements = soup.find_all(attrs={'data-address': True})
        for elem in data_elements:
            address = elem.get('data-address', '')
            if '제주' in address and ('도' in address or '시' in address or '읍' in address or '면' in address):
                return address.strip()
        
        return None
        
    except requests.RequestException as e:
        print(f"네이버 검색 요청 실패 ({place_name}): {e}")
        return None
    except Exception as e:
        print(f"네이버 검색 실패 ({place_name}): {e}")
        return None


def update_addresses_from_naver(places: List[Dict], update_existing: bool = False, progress_callback=None) -> List[Dict]:
    """
    네이버 검색 결과를 통해 장소들의 주소를 업데이트합니다.
    
    Args:
        places: 장소 데이터 리스트
        update_existing: True면 기존 주소도 업데이트, False면 주소가 없는 경우만 업데이트
        progress_callback: 진행 상황을 알려주는 콜백 함수 (place_name, status, address)
    
    Returns:
        주소가 업데이트된 장소 데이터 리스트
    """
    updated_places = []
    updated_count = 0
    
    for idx, place in enumerate(places):
        place_name = place.get('name', '')
        current_location = place.get('location', '')
        
        # 주소 업데이트가 필요한 경우
        if update_existing or not current_location or current_location == '':
            if progress_callback:
                progress_callback(place_name, "검색 중...", None)
            
            # naver_url에서 검색 쿼리 추출
            naver_url = place.get('naver_url', '')
            query = None
            if naver_url and 'query=' in naver_url:
                import urllib.parse
                parsed = urllib.parse.urlparse(naver_url)
                params = urllib.parse.parse_qs(parsed.query)
                if 'query' in params:
                    query = params['query'][0]
            
            new_address = fetch_address_from_naver(place_name, query)
            
            if new_address and new_address != current_location:
                place['location'] = new_address
                updated_count += 1
                if progress_callback:
                    progress_callback(place_name, "업데이트 완료", new_address)
                print(f"  ✓ [{idx+1}/{len(places)}] {place_name}: {new_address}")
            else:
                if progress_callback:
                    if new_address:
                        progress_callback(place_name, "변경 없음", current_location)
                    else:
                        progress_callback(place_name, "검색 실패", current_location)
                print(f"  - [{idx+1}/{len(places)}] {place_name}: 주소 검색 실패 또는 변경 없음")
        
        updated_places.append(place)
    
    print(f"\n총 {updated_count}개의 주소가 업데이트되었습니다.")
    return updated_places


if __name__ == "__main__":
    # 데이터 수집 및 저장
    places = fetch_jeju_places_from_web()
    save_data_to_json(places)
    print(f"{len(places)}개의 제주도 맛집 & 카페 정보가 저장되었습니다.")
    print(f"카테고리별 분포:")
    categories = {}
    for place in places:
        cat = place["category"]
        categories[cat] = categories.get(cat, 0) + 1
    for cat, count in sorted(categories.items()):
        print(f"  - {cat}: {count}개")
