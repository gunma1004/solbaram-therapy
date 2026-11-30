from pathlib import Path

BASE_URL = "https://solbaram-therapy.netlify.app"

REGIONS = {
    # 서울특별시 4대 권역
    "seoul-gangnam": {
        "label": "강남·서초·송파",
        "placename": "서울특별시 강남·서초·송파",
        "lat": "37.497942",
        "lng": "127.027621",
        "title": "강남·서초·송파 방문 테라피 | 솔바람테라피 - 코스 기준·도착 시간 안내",
        "desc": "강남·서초·송파 자택 및 호텔 객실 평균 25분 내 방문. 위생 점검과 코스 기준을 통과한 6개 검증 테라피의 특징과 연락처를 팩트 중심으로 안내합니다.",
        "map_q": "%EC%84%9C%EC%9A%B8%ED%8A%B9%EB%B3%84%EC%8B%9C+%EA%B0%95%EB%82%A8%EA%B5%AC+%ED%85%8C%ED%97%A4%EB%9E%80%EB%A1%9C",
        "zoom": "13",
    },
    "seoul-mapo": {
        "label": "마포·용산·영등포",
        "placename": "서울특별시 마포·용산·영등포",
        "lat": "37.543967",
        "lng": "126.951078",
        "title": "마포·용산·영등포 방문 테라피 | 솔바람테라피 - 코스 기준·도착 시간 안내",
        "desc": "마포·홍대·여의도·용산권 자택 및 숙소 24시 방문 케어 안내. 6개 제휴 업체의 위생 기준, 준비 공간, 코스별 특징을 한눈에 비교해 보세요.",
        "map_q": "%EC%84%9C%EC%9A%B8%ED%8A%B9%EB%B3%84%EC%8B%9C+%EB%A7%88%ED%8F%AC%EA%B5%AC+%EA%B3%B5%EB%8D%95%EC%97%AD",
        "zoom": "13",
    },
    "seoul-gangseo": {
        "label": "강서·마곡·구로",
        "placename": "서울특별시 강서·마곡·구로",
        "lat": "37.560054",
        "lng": "126.826066",
        "title": "강서·마곡·구로 방문 테라피 | 솔바람테라피 - 코스 기준·도착 시간 안내",
        "desc": "강서 마곡·화곡 및 구로·양천권 30분 내외 방문 배정. 6개 검증 테라피의 수기·스웨디시 코스 구성과 사전 준비 기준을 안내합니다.",
        "map_q": "%EC%84%9C%EC%9A%B8%ED%8A%B9%EB%B3%84%EC%8B%9C+%EA%B0%95%EC%84%9C%EA%B5%AC+%EB%A7%88%EA%B3%A1%EB%8F%99",
        "zoom": "13",
    },
    "seoul-gangbuk": {
        "label": "성동·광진·노원",
        "placename": "서울특별시 성동·광진·노원",
        "lat": "37.540372",
        "lng": "127.069214",
        "title": "성동·광진·노원 방문 테라피 | 솔바람테라피 - 코스 기준·도착 시간 안내",
        "desc": "성수·건대·왕십리부터 노원·강북권까지 방문 가능한 6개 제휴 테라피 안내. 코스 기준과 위생 점검 사항을 투명하게 비교해 보세요.",
        "map_q": "%EC%84%9C%EC%9A%B8%ED%8A%B9%EB%B3%84%EC%8B%9C+%EA%B4%91%EC%A7%84%EA%B5%AC+%EA%B1%B4%EB%8C%80%EC%9E%85%EA%B5%AC%EC%97%AD",
        "zoom": "13",
    },
    # 경기도 4대 권역
    "gyeonggi-seongnam": {
        "label": "성남·분당·판교",
        "placename": "경기도 성남시 분당·판교",
        "lat": "37.382782",
        "lng": "127.118905",
        "title": "성남·분당·판교 방문 테라피 | 솔바람테라피 - 코스 기준·도착 시간 안내",
        "desc": "분당 정자·서현·야탑 및 판교·성남 전 지역 30분 내 방문 배정. 6개 검증 홈케어 업체의 관리 특징과 연락처를 팩트 중심으로 확인하세요.",
        "map_q": "%EA%B2%BD%EA%B8%B0%EB%8F%84+%EC%84%B1%EB%82%A8%EC%8B%9C+%EB%B6%84%EB%8B%B9%EA%B5%AC+%EC%84%9C%ED%98%84%EC%97%AD",
        "zoom": "13",
    },
    "gyeonggi-suwon": {
        "label": "수원·용인·화성",
        "placename": "경기도 수원·용인·화성",
        "lat": "37.263573",
        "lng": "127.028601",
        "title": "수원·용인·화성 방문 테라피 | 솔바람테라피 - 코스 기준·도착 시간 안내",
        "desc": "수원 인계·영통·광교 및 용인 수지·기흥·동탄권 방문 케어 안내. 거점 배차 기준을 갖춘 6개 제휴 테라피의 코스 특징을 소개합니다.",
        "map_q": "%EA%B2%BD%EA%B8%B0%EB%8F%84+%EC%88%98%EC%9B%90%EC%8B%9C+%ED%8C%94%EB%8B%AC%EA%B5%AC+%EC%9D%B8%EA%B3%84%EB%8F%99",
        "zoom": "12",
    },
    "gyeonggi-goyang": {
        "label": "고양·일산·파주",
        "placename": "경기도 고양·일산·파주",
        "lat": "37.658405",
        "lng": "126.832021",
        "title": "고양·일산·파주 방문 테라피 | 솔바람테라피 - 코스 기준·도착 시간 안내",
        "desc": "일산 라페스타·웨스턴돔·화정 및 파주 운정권 자택·오피스텔 방문 테라피 비교. 6개 검증 업체의 코스 구성과 예약 정보를 확인하세요.",
        "map_q": "%EA%B2%BD%EA%B8%B0%EB%8F%84+%EA%B3%A0%EC%96%91%EC%8B%9C+%EC%9D%BC%EC%82%B0%EB%8F%99%EA%B5%AC+%EC%A0%95%EB%B0%9C%EC%82%B0%EC%97%AD",
        "zoom": "12",
    },
    "gyeonggi-bucheon": {
        "label": "부천·안양·광명",
        "placename": "경기도 부천·안양·광명",
        "lat": "37.503405",
        "lng": "126.766033",
        "title": "부천·안양·광명 방문 테라피 | 솔바람테라피 - 코스 기준·도착 시간 안내",
        "desc": "부천 상동·중동 및 안양 평촌·범계·광명권 평균 30분 내 방문 배정. 6개 검증 테라피의 전문 분야와 이용 전 준비 기준을 안내합니다.",
        "map_q": "%EA%B2%BD%EA%B8%B0%EB%8F%84+%EB%B6%80%EC%B2%9C%EC%8B%9C+%EC%83%81%EB%8F%99%EC%97%AD",
        "zoom": "12",
    },
    # 인천광역시 2대 권역
    "incheon-songdo": {
        "label": "송도·연수·남동",
        "placename": "인천광역시 송도·연수·남동",
        "lat": "37.383044",
        "lng": "126.656293",
        "title": "인천 송도·연수·남동 방문 테라피 | 솔바람테라피 - 코스 기준·도착 시간",
        "desc": "송도국제도시·연수구·구월동 자택 및 호텔 객실 방문 홈케어 안내. 위생 비품을 지참해 방문하는 6개 검증 업체의 특징을 비교해 보세요.",
        "map_q": "%EC%9D%B8%EC%B2%9C%EA%B4%91%EC%97%AD%EC%8B%9C+%EC%97%B0%EC%88%98%EA%B5%AC+%EC%86%A1%EB%8F%84%EB%8F%99",
        "zoom": "13",
    },
    "incheon-bupyeong": {
        "label": "부평·계양·서구",
        "placename": "인천광역시 부평·계양·서구",
        "lat": "37.489506",
        "lng": "126.722661",
        "title": "인천 부평·계양·서구 방문 테라피 | 솔바람테라피 - 코스 기준·도착 시간",
        "desc": "부평역·계산동·청라국제도시 전 지역 실시간 방문 배정. 6개 제휴 테라피의 코스별 특징, 준비 공간, 연락처를 한눈에 확인하세요.",
        "map_q": "%EC%9D%B8%EC%B2%9C%EA%B4%91%EC%97%AD%EC%8B%9C+%EB%B6%80%ED%8F%89%EA%B5%AC+%EB%B6%80%ED%8F%89%EC%97%AD",
        "zoom": "13",
    },
}

template = Path("index.html").read_text(encoding="utf-8")

for slug, info in REGIONS.items():
    page_url = f"{BASE_URL}/{slug}/"
    html = (
        template.replace(
            '<meta name="geo.placename" content="서울·경기·인천 수도권" />',
            f'<meta name="geo.placename" content="{info["placename"]}" />',
        )
        .replace(
            '<meta name="geo.position" content="37.566535;126.977969" />',
            f'<meta name="geo.position" content="{info["lat"]};{info["lng"]}" />',
        )
        .replace(
            '<meta name="ICBM" content="37.566535, 126.977969" />',
            f'<meta name="ICBM" content="{info["lat"]}, {info["lng"]}" />',
        )
        .replace(
            '"latitude": 37.566535,\n            "longitude": 126.977969',
            f'"latitude": {info["lat"]},\n            "longitude": {info["lng"]}',
        )
        .replace(
            "<title>솔바람테라피 | 서울·경기·인천 출장 케어 코스 및 마사지 가이드</title>",
            f"<title>{info['title']}</title>",
        )
        .replace(
            'content="서울·경기·인천 자택과 호텔에서 받는 검증 홈케어 6곳 비교. 거점별 평균 도착 시간, 2m×1m 준비 공간, 위생 기준과 코스별 특징을 팩트 중심으로 안내합니다."',
            f'content="{info["desc"]}"',
        )
        .replace(
            'content="서울·경기·인천 자택과 호텔에서 받는 검증 홈케어 6곳 비교. 거점별 평균 도착 시간, 2m×1m 준비 공간, 위생 기준을 팩트 중심으로 안내합니다."',
            f'content="{info["desc"]}"',
        )
        .replace(
            '<link rel="canonical" href="https://solbaram-therapy.netlify.app/" />',
            f'<link rel="canonical" href="{page_url}" />',
        )
        .replace(
            '<meta property="og:title" content="솔바람테라피 | 서울·경기·인천 출장 케어 코스 및 마사지 가이드" />',
            f'<meta property="og:title" content="{info["title"]}" />',
        )
        .replace(
            '<meta property="og:url" content="https://solbaram-therapy.netlify.app/" />',
            f'<meta property="og:url" content="{page_url}" />',
        )
        .replace(
            '"@id": "https://solbaram-therapy.netlify.app/",\n        "url": "https://solbaram-therapy.netlify.app/"',
            f'"@id": "{page_url}",\n        "url": "{page_url}"',
        )
        .replace(
            '"name": "서울·경기·인천 검증된 방문 테라피 제휴 목록"',
            f'"name": "{info["label"]} 검증된 방문 테라피 제휴 목록"',
        )
        .replace(
            '"url": "https://solbaram-therapy.netlify.app/"',
            f'"url": "{page_url}"',
        )
        .replace(
            "솔바람테라피 — 서울·경기·인천 출장 케어 비교 및 예약 안내",
            f"솔바람테라피 — {info['label']} 방문 케어 비교 및 예약 안내",
        )
        .replace(
            "서울·경기·인천 실시간 예약 가능 제휴 테라피 (6곳)",
            f"{info['label']} 실시간 예약 가능 제휴 테라피 (6곳)",
        )
        .replace(
            "서비스 권역 및 주요 거점 지도 (서울·경기·인천)",
            f"서비스 권역 및 주요 거점 지도 ({info['label']})",
        )
        .replace(
            "https://maps.google.com/maps?q=%EC%84%9C%EC%9A%B8%ED%8A%B9%EB%B3%84%EC%8B%9C&t=&z=10&ie=UTF8&iwloc=&output=embed",
            f"https://maps.google.com/maps?q={info['map_q']}&t=&z={info['zoom']}&ie=UTF8&iwloc=&output=embed",
        )
        .replace(
            f'<a href="/{slug}/">{info["label"]}</a>',
            f'<a href="/{slug}/" class="active">{info["label"]}</a>',
        )
        .replace(
            '<a href="/" class="active">서울·경기·인천 전체</a>',
            '<a href="/">서울·경기·인천 전체</a>',
        )
    )

    out_dir = Path(slug)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(html, encoding="utf-8")

urls = [f"{BASE_URL}/"] + [f"{BASE_URL}/{slug}/" for slug in REGIONS]
sitemap_xml = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join(
        f"  <url><loc>{u}</loc><changefreq>daily</changefreq><priority>{'1.0' if u == BASE_URL + '/' else '0.9'}</priority></url>"
        for u in urls
    )
    + "\n</urlset>\n"
)
Path("sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

robots_txt = (
    "User-agent: *\n"
    "Allow: /\n\n"
    f"Sitemap: {BASE_URL}/sitemap.xml\n"
)
Path("robots.txt").write_text(robots_txt, encoding="utf-8")

print("GEO 적용 10개 권역 정적 페이지 + sitemap.xml + robots.txt 생성 완료")