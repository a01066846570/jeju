"""
Streamlit UI 컴포넌트 모듈
카드 UI 및 지도 UI를 제공합니다.
"""
import streamlit as st
import folium
from streamlit_folium import st_folium
from typing import List, Dict


def display_place_card(place: Dict) -> None:
    """장소 정보를 카드 형태로 표시합니다."""
    # 메뉴 이미지 URL 가져오기
    menu_image = place.get('menu_image', 'https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=400')
    naver_url = place.get('naver_url', f"https://search.naver.com/search.naver?query=제주+{place['name']}")
    
    # 메뉴별 가격 표시 생성
    menu_items = place.get('menu_items', [])
    menu_price_html = ""
    if menu_items:
        menu_price_html = "<div style='margin-top: 10px; padding: 10px; background-color: #f5f5f5; border-radius: 5px;'>"
        menu_price_html += "<p style='margin: 5px 0; font-weight: bold; color: #333;'>🍽️ 대표 메뉴 가격:</p>"
        for item in menu_items[:3]:  # 최대 3개만 표시
            menu_price_html += f"<p style='margin: 3px 0; font-size: 13px; color: #666;'>• {item.get('name', '')}: <strong style='color: #ff6b6b;'>{item.get('price', '')}</strong></p>"
        menu_price_html += "</div>"
    else:
        # menu_items가 없으면 기본 메뉴 표시
        menu_price_html = f"<p style='color: #666; font-size: 14px; margin: 5px 0;'><strong>🍽️ 대표 메뉴:</strong> {place['menu']}</p>"
    
    # 카드 스타일 적용 (사진 제거)
    card_html = f"""
    <div style="
        border: 1px solid #e0e0e0;
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
        background-color: #ffffff;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    ">
        <div>
            <h3 style="color: #1f77b4; margin-top: 0;">{place['name']}</h3>
            <p style="color: #666; font-size: 14px; margin: 5px 0;"><strong>📍 위치:</strong> {place['location']}</p>
            <p style="color: #666; font-size: 14px; margin: 5px 0;"><strong>📝 설명:</strong> {place['description']}</p>
            {menu_price_html}
            <div style="display: flex; gap: 20px; margin-top: 10px; flex-wrap: wrap;">
                <span style="color: #ffa500; font-weight: bold;">⭐ {place['rating']} / 5.0</span>
                <span style="color: #4ecdc4; font-weight: bold;">🏷️ {place['category']}</span>
            </div>
            <div style="margin-top: 10px;">
                <a href="{naver_url}" target="_blank" style="
                    display: inline-block;
                    padding: 8px 16px;
                    background-color: #03C75A;
                    color: white;
                    text-decoration: none;
                    border-radius: 5px;
                    font-size: 14px;
                    font-weight: bold;
                ">🔍 네이버에서 보기</a>
            </div>
        </div>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)


def display_places_grid(places: List[Dict], cols: int = 2) -> None:
    """장소들을 그리드 형태로 표시합니다."""
    if not places:
        st.info("선택한 카테고리에 해당하는 장소가 없습니다.")
        return
    
    # 그리드 레이아웃 생성
    num_cols = min(cols, len(places))
    columns = st.columns(num_cols)
    
    for idx, place in enumerate(places):
        col_idx = idx % num_cols
        with columns[col_idx]:
            display_place_card(place)


def create_map(places: List[Dict]) -> folium.Map:
    """장소들을 지도에 표시하는 Folium 지도를 생성합니다."""
    if not places:
        # 제주도 중심 좌표
        center_lat, center_lon = 33.4996, 126.5312
    else:
        # 장소들의 평균 좌표 계산
        center_lat = sum(p['latitude'] for p in places) / len(places)
        center_lon = sum(p['longitude'] for p in places) / len(places)
    
    # 지도 생성
    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=11,
        tiles='OpenStreetMap'
    )
    
    # 카테고리별 색상 매핑
    category_colors = {
        "한식": "red",
        "해산물": "blue",
        "카페": "green",
        "디저트": "purple",
        "이색맛집": "orange",
        "오메기떡": "pink",
        "제주갈치": "lightblue",
        "제주삼겹살": "darkred"
    }
    
    # 각 장소를 마커로 표시
    for place in places:
        color = category_colors.get(place['category'], 'gray')
        
        # 가격대를 숫자로 표시 (price_for_4 우선, 없으면 price_range 기호를 숫자로 변환)
        price_display = place.get('price_for_4', '')
        if not price_display:
            # price_for_4가 없으면 price_range를 숫자로 변환
            price_mapping = {
                "₩": "30,000원",
                "₩₩": "50,000원",
                "₩₩₩": "100,000원",
                "₩₩₩₩": "150,000원"
            }
            price_display = price_mapping.get(place.get('price_range', ''), place.get('price_range', '가격 정보 없음'))
        
        # 팝업 내용 생성
        popup_html = f"""
        <div style="width: 200px;">
            <h4 style="margin: 5px 0; color: #1f77b4;">{place['name']}</h4>
            <p style="margin: 3px 0; font-size: 12px;"><strong>카테고리:</strong> {place['category']}</p>
            <p style="margin: 3px 0; font-size: 12px;"><strong>위치:</strong> {place['location']}</p>
            <p style="margin: 3px 0; font-size: 12px;"><strong>평점:</strong> ⭐ {place['rating']} / 5.0</p>
            <p style="margin: 3px 0; font-size: 12px;"><strong>4인 기준 가격:</strong> {price_display}</p>
            <p style="margin: 3px 0; font-size: 12px;"><strong>메뉴:</strong> {place['menu']}</p>
        </div>
        """
        
        folium.Marker(
            location=[place['latitude'], place['longitude']],
            popup=folium.Popup(popup_html, max_width=250),
            tooltip=place['name'],
            icon=folium.Icon(color=color, icon='cutlery', prefix='fa')
        ).add_to(m)
    
    return m


def display_map(places: List[Dict]) -> None:
    """지도를 Streamlit에 표시합니다."""
    if not places:
        st.info("표시할 장소가 없습니다.")
        return
    
    m = create_map(places)
    st_folium(m, width=700, height=500, returned_objects=[])


def display_statistics(places: List[Dict]) -> None:
    """통계 정보를 표시합니다."""
    if not places:
        return
    
    st.subheader("📊 통계 정보")
    
    # 카테고리별 개수
    category_counts = {}
    total_rating = 0
    
    for place in places:
        cat = place['category']
        category_counts[cat] = category_counts.get(cat, 0) + 1
        total_rating += place['rating']
    
    avg_rating = total_rating / len(places) if places else 0
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("총 장소 수", len(places))
    
    with col2:
        st.metric("평균 평점", f"{avg_rating:.1f} / 5.0")
    
    with col3:
        st.metric("카테고리 수", len(category_counts))
    
    # 카테고리별 분포
    if category_counts:
        st.write("**카테고리별 분포:**")
        for cat, count in sorted(category_counts.items(), key=lambda x: x[1], reverse=True):
            st.write(f"- {cat}: {count}개")

