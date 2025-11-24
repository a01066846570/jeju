"""
제주도 맛집 & 카페 리스트 Streamlit 애플리케이션
메인 애플리케이션 파일
"""
import streamlit as st
import pandas as pd
from data_fetcher import (
    fetch_jeju_places_from_web,
    save_data_to_json,
    load_data_from_json,
    get_places_by_category,
    update_addresses_from_naver
)
from ui_components import (
    display_place_card,
    display_places_grid,
    display_map,
    display_statistics
)

# 페이지 설정
st.set_page_config(
    page_title="제주도 맛집 & 카페 리스트",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS 스타일 추가
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 20px 0;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        padding-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# 메인 헤더
st.markdown('<h1 class="main-header">🍽️ 제주도 맛집 & 카페 리스트</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">제주도의 트렌디한 맛집과 카페를 찾아보세요!</p>', unsafe_allow_html=True)

# 사이드바 구성
st.sidebar.title("🔍 필터 옵션")

# 카테고리 선택
category = st.sidebar.selectbox(
    "카테고리 선택",
    ["전체", "한식", "해산물", "카페", "디저트", "이색맛집", "오메기떡", "제주갈치", "제주삼겹살"],
    help="원하는 카테고리를 선택하세요"
)

# 정렬 옵션
sort_option = st.sidebar.selectbox(
    "정렬 기준",
    ["평점 높은 순", "평점 낮은 순", "이름 순", "가격대 순"],
    help="장소 목록을 정렬하는 기준을 선택하세요"
)

# 데이터 로드
@st.cache_data(ttl=3600)  # 1시간마다 캐시 갱신
def load_places_data(use_cached: bool = True):
    """장소 데이터를 로드합니다 (캐싱 적용)."""
    # JSON 파일에서 먼저 로드 시도
    if use_cached:
        cached_places = load_data_from_json()
        if cached_places:
            return cached_places
    
    # 캐시가 없으면 새로 수집
    places = fetch_jeju_places_from_web()
    save_data_to_json(places)
    return places

# 주소 업데이트 버튼 (사이드바에 추가될 예정)
places = load_places_data()

# 선택한 카테고리에 따라 필터링
filtered_places = get_places_by_category(category, places)

# 정렬 적용
if sort_option == "평점 높은 순":
    filtered_places = sorted(filtered_places, key=lambda x: x['rating'], reverse=True)
elif sort_option == "평점 낮은 순":
    filtered_places = sorted(filtered_places, key=lambda x: x['rating'])
elif sort_option == "이름 순":
    filtered_places = sorted(filtered_places, key=lambda x: x['name'])
elif sort_option == "가격대 순":
    price_order = {"₩": 1, "₩₩": 2, "₩₩₩": 3, "₩₩₩₩": 4}
    filtered_places = sorted(filtered_places, key=lambda x: price_order.get(x['price_range'], 5))

# 통계 정보 표시
if filtered_places:
    display_statistics(filtered_places)
    st.divider()

# 메인 컨텐츠 영역
tab1, tab2, tab3 = st.tabs(["📋 리스트 보기", "🗺️ 지도 보기", "📊 데이터 테이블"])

with tab1:
    st.subheader(f"'{category}' 카테고리 장소 목록 ({len(filtered_places)}개)")
    
    if filtered_places:
        # 리스트 형태로 표시
        for place in filtered_places:
            display_place_card(place)
    else:
        st.info("선택한 카테고리에 해당하는 장소가 없습니다.")

with tab2:
    st.subheader("🗺️ 지도에서 위치 확인")
    
    if filtered_places:
        display_map(filtered_places)
        
        # 지도 아래 장소 목록 요약
        st.write("**지도에 표시된 장소:**")
        for place in filtered_places:
            st.write(f"- **{place['name']}** ({place['category']}) - {place['location']}")
    else:
        st.info("표시할 장소가 없습니다.")

with tab3:
    st.subheader("📊 데이터 테이블")
    
    if filtered_places:
        # DataFrame으로 변환
        df = pd.DataFrame(filtered_places)
        
        # 표시할 컬럼 선택
        # price_for_4가 없으면 기본값 설정
        if 'price_for_4' not in df.columns:
            df['price_for_4'] = df['price_range'].map({
                "₩": "30,000원",
                "₩₩": "50,000원",
                "₩₩₩": "100,000원",
                "₩₩₩₩": "150,000원"
            }).fillna("50,000원")
        
        display_columns = ['name', 'category', 'location', 'menu', 'price_for_4', 'rating']
        df_display = df[display_columns].copy()
        df_display.columns = ['이름', '카테고리', '위치', '대표 메뉴', '4인 기준 가격', '평점']
        
        st.dataframe(
            df_display,
            use_container_width=True,
            hide_index=True
        )
        
        # CSV 다운로드 버튼
        csv = df_display.to_csv(index=False, encoding='utf-8-sig')
        st.download_button(
            label="📥 CSV 파일로 다운로드",
            data=csv,
            file_name=f"jeju_places_{category}.csv",
            mime="text/csv"
        )
    else:
        st.info("표시할 데이터가 없습니다.")

# 사이드바 주소 업데이트 섹션
st.sidebar.divider()
st.sidebar.markdown("### 🔄 주소 업데이트")

if st.sidebar.button("📍 네이버에서 주소 업데이트", help="네이버 검색 결과를 통해 정확한 주소로 업데이트합니다. 시간이 걸릴 수 있습니다."):
    try:
        progress_container = st.sidebar.empty()
        status_text = st.sidebar.empty()
        
        # 진행 상황 표시용
        progress_info = []
        
        def progress_callback(place_name, status, address):
            progress_info.append({
                'name': place_name,
                'status': status,
                'address': address
            })
            # 최근 5개만 표시
            recent = progress_info[-5:]
            status_text.text(f"처리 중: {len(progress_info)}/{len(places)}개")
            progress_text = "\n".join([f"- {p['name']}: {p['status']}" for p in recent])
            progress_container.text_area("진행 상황", progress_text, height=100, disabled=True)
        
        # 주소 업데이트 실행
        with st.spinner("네이버에서 주소를 검색하고 업데이트하는 중... (시간이 걸릴 수 있습니다)"):
            updated_places = update_addresses_from_naver(places, update_existing=True, progress_callback=progress_callback)
            
            # 업데이트된 데이터 저장
            save_data_to_json(updated_places)
            
            # 캐시 초기화
            load_places_data.clear()
            
            progress_container.empty()
            status_text.empty()
            
            # 업데이트된 주소 개수 계산
            updated_count = sum(1 for p in progress_info if p['status'] == '업데이트 완료')
            
            st.sidebar.success(f"✅ 주소 업데이트 완료! ({updated_count}개 업데이트)")
            st.success(f"주소가 업데이트되었습니다. {updated_count}개의 주소가 변경되었습니다. 페이지를 새로고침해주세요.")
            
            # 세션 상태 업데이트
            st.session_state.places_updated = True
            
    except Exception as e:
        st.sidebar.error(f"❌ 주소 업데이트 실패: {str(e)}")
        st.error(f"주소 업데이트 중 오류가 발생했습니다: {str(e)}")

# 업데이트 후 페이지 새로고침 필요 알림
if st.session_state.get('places_updated', False):
    st.sidebar.info("ℹ️ 페이지를 새로고침하면 업데이트된 주소를 볼 수 있습니다.")
    if st.sidebar.button("🔄 페이지 새로고침"):
        st.rerun()

# 사이드바 하단 정보
st.sidebar.divider()
st.sidebar.markdown("""
    ### ℹ️ 정보
    - 이 앱은 제주도의 인기 맛집과 카페 정보를 제공합니다.
    - 데이터는 주기적으로 업데이트됩니다.
    - 지도에서 장소의 정확한 위치를 확인할 수 있습니다.
    - 주소가 정확하지 않은 경우 위의 "주소 업데이트" 버튼을 클릭하세요.
""")

# 푸터
st.divider()
st.markdown("""
    <div style="text-align: center; color: #666; padding: 20px;">
        <p>제주도 맛집 & 카페 리스트 | 데이터 출처: 웹 검색 및 수집</p>
        <p style="font-size: 0.9rem;">© 2024 제주도 맛집 가이드</p>
    </div>
""", unsafe_allow_html=True)

