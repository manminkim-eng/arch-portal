# -*- coding: utf-8 -*-
"""
MANMIN 건축 계산서 통합 포털 — index.html 생성기
  · 도구·근거 데이터는 아래 TOOLS / LAWS 한 곳에서만 관리한다.
  · 원칙(2026-10-29 MIN 승인): 포털에는 근거 조문·시행일만 싣고, 수치 기준은 각 계산서에 둔다.
  · 근거 확인: LawMCP(국가법령정보) 2026-10-30 조회 — 법령 현행 시행일 · 조문 제목, 행정규칙 발령일.
사용: python build_portal.py  →  ../index.html
"""
import html, os, datetime

VER = "1.0.59"  # 1.0.59 (2027-01-01) 매스 · 사업성 검토(88) 카드 글을 전북 14 · 충남 14 · 전남 22개 시 · 군 조례로(88 v6.1.10) / 1.0.58 (2027-01-01) 매스 · 사업성 검토(88 · 회원 전용) 추가 — 계산서 21종 · 대가 8 · 근거 29행(주차장법 시행규칙 신규, 건축법 · 시행령 · 국토계획법 · 주차장법 행에 88) · 카드 판을 실제 배포 판에 맞춤(31 · 34 · 43 · 49 · 53 ~ 56) / 1.0.57 (2026-12-29) 54 · 55 · 56 카드 「회원 전용」 표기 · 카드 판 54 6.1.18 · 55 6.1.21 · 56 6.1.15 · 1.0.56 실제 배포 판에 맞춤(2026-12-29 §25-6-265, 1.0.54~56은 공통 구간 주입 회차) · 1.0.53 (2026-12-17) 착공 전 의무 판정(58) 추가 — 계산서 20종 · 인허가 10 · 근거표에 건설기술 진흥법(안전 · 품질) · 산업안전보건법 · 산업안전보건관리비 고시 · 지하안전법 행 추가, 시설물안전법 제7조 · 영 제4조(LawMCP 2026-12-17 대조, §25-6-211) / 1.0.52 (2026-12-17) 인증 의무대상 판정(57) 추가 — 계산서 19종 · 에너지 3 · 근거표에 녹색건축물 조성 지원법 시행령 · 공공기관 에너지이용 합리화 추진에 관한 규정 · 재생에너지 촉진법 행 추가, 녹색건축물법 제16조 · 제17조 · 설계기준 제3조 · 편의증진법 시행령 제5조의2(LawMCP 2026-12-17 대조, §25-6-208) · 생성기가 MM-INSTALL 구간을 보존 / 1.0.51 (2026-12-17) 설치 안내 MM-INSTALL v1.0(§25-6-206) / 1.0.50 (2026-12-09) LCC · VE 대안 비교(56) 추가 — 계산서 18종 · 대가 7 · 근거표에 설계공모 · 설계VE 지침 · 건설기술 진흥법 시행령 제75조 · 공동주택관리법 시행규칙 별표 1 · 예비타당성조사 수행 총괄지침 제50조 행(LawMCP 2026-12-09 대조, §25-6-154) · 이용 잠금 도구(허가받은 이용자 전용) / 1.0.49 (2026-12-04) 카드 판 44 허가조서 6.1.31 · 설명에 세움터 · 협회 체크리스트 엑셀 불러오기(§25-6-139) / 1.0.48 (2026-12-03) 마감재 비교(55) 추가 — 계산서 17종 · 인허가 9 · 근거표 건축법 시행령 제61조 · 피난방화규칙 제24조 적용 도구 55(LawMCP 2026-12-03 대조, §25-6-136) · 이용 잠금 도구(허가받은 이용자 전용) / 1.0.47 (2026-12-02) 개략공사비(54) 추가 — 계산서 16종 · 대가 6 · 근거표에 건축서비스산업 진흥법 제23조②(LawMCP 2026-12-02 대조, §25-6-132) · 이용 잠금 도구(허가받은 이용자 전용) / 1.0.46 (2026-11-30) 대지분석(53) 추가 — 계산서 15종 · 인허가 8 · 국토계획법 행에 법 제79조 · 제84조 · 영 제86조 · 제94조, 건축법 행에 제44조 · 제46조, 건축법 시행령 제119조 적용 도구 53(LawMCP 2026-11-30 대조, §25-6-128) / 1.0.45 (2026-11-29) 카드 판 36 국토이용 6.1.9 · 44 허가조서 6.1.30 · 36 설명에 조례 지역(전북 · 전남 · 충남) · 건축주 간단 보기(§25-6-125) / 1.0.44 (2026-11-28) 웹 코드 보호 3단계 — 하단 「무단 복제 · 재배포 금지」 · 배포본은 69 build.mjs 빌드 산출물(생성기 동기화 2026-11-29: 하단 문구 · LF 출력) / 1.0.43 (2026-11-27) 휴대폰(640px 이하) 근거 표 카드형 — 법령별 카드 · 조문 칩 · 적용 도구 번호 링크 배지(44px), 641px 이상 표 그대로 · 글자 불변 · MIN 「F1~F3 모두 승인」 / 1.0.42 (2026-11-27) 카드 판 44 허가조서 6.1.28 · 설명에 별지 제24호서식(사용승인조서) · 근거표 건축법 제16조 · 제26조, 시행령 제12조 ③, 시행규칙 제20조 · 별표 5 · 별지 제24호서식(준공 설계개요 선판정, LawMCP 2026-11-27 대조, §25-6-122) / 1.0.41 (2026-11-26) 건축 설계검토(49) 추가 — 계산서 14종 · 인허가 7 · 근거 17행(건축법 시행령 행에 제34조 · 제35조 · 제46조 · 제89조 · 제90조 · 제119조 · 피난방화규칙 · 설비규칙 행, LawMCP 2026-11-26 대조, §25-6-120) / 1.0.40 (2026-11-25) 헤더 고정 — 분류 탭 줄 sticky(태블릿 · 데스크톱만, 휴대폰 고정 없음 · 공통 원본 MM-HEADER v1.0 · 67.개발자료[헤더고정]) · 생성 때 MM-HEADER 구간 보존 / 1.0.39 (2026-11-25) 카드 판 35 용도변경 6.1.5 · 32 해체감리 6.1.4 · 48 안전대가 6.1.4 · 33 상주감리 6.1.6 · 근거표 전 행 대조 2026-11-25(편의법 2026-11-12 시행 · 조문 제목 · 해체 고시 정식 이름 · 지침 제55~62조 · 별표 21~27) · 건축법 제61조 「개정 시행」(건축 4차 교차검증 반영, §25-6-112) / 1.0.38 (2026-11-24) 카드 판 30 공공대가 · 34 공기산정 6.1.5 · 근거표 엔지니어링사업대가의 기준 고시 2026-11-20 시행(제2026-124호)(건축 3차 교차검증 반영 · 매뉴얼 Ver-6.1, §25-6-111) / 1.0.37 (2026-11-24) 카드 판 36 국토이용 6.1.4 · 39 성능지표 6.1.5 · 31 열관류율 6.1.6(건축 2차 교차검증 반영 · 매뉴얼 Ver-6.1, §25-6-110) / 1.0.36 (2026-11-24) 카드 판 38 일조사선 · 43 편의시설 6.1.4 · 40 주차장법 6.1.5(건축 1차 교차검증 반영 · 매뉴얼 Ver-6.1, §25-6-109) / 1.0.35 (2026-11-24) 카드 판 44 허가조서 6.1.23(건축법 제61조 개정 메모 · 매뉴얼 v6.1.23, §25-6-108) / 1.0.34 (2026-11-20) 카드 판 32 해체감리 6.1.3 · 33 상주감리 6.1.5 · 48 안전대가 6.1.3(노임 적용연도 선택 · 매뉴얼 Ver-6.1, §25-6-98) / 1.0.33 (2026-11-20) 카드 판 44 허가조서 6.1.22(PDF 읽기 보강 · 매뉴얼 개정, §25-6-97) / 1.0.32 (2026-11-19) 카드 판 35 용도변경 6.1.4 · 44 허가조서 6.1.19(기록 누락 정리 · §25-6-96) / 1.0.31 (2026-11-14) 카드 판 44 허가조서 6.1.18(한국건축규정 적용 고시 날짜별 표기, §25-6-93) / 1.0.30 (2026-11-13) 카드 판 44 허가조서 6.1.17(1112 대조 개선 · 세부 호 자동 선택 · 매뉴얼 개정, §25-6-92) / 1.0.29 (2026-11-13) 카드 판 44 허가조서 6.1.16(자동 선판정 전체 항목 · 매뉴얼 개정, §25-6-91) / 1.0.28 (2026-11-13) 카드 판 44 허가조서 6.1.12(조례 별표 9곳 · 천안 건폐율 · 용적률, §25-6-90) / 1.0.27 (2026-11-13) 카드 판 44 허가조서 6.1.11(html2canvas SRI, §25-6-89) / 1.0.26 (2026-11-13) 카드 판 44 허가조서 6.1.10(전남 · 충남 조례 51곳, §25-6-88) / 1.0.25 (2026-11-12) 카드 판 12종 한 단계씩(html2canvas SRI, 정밀검토 B8 · §25-6-87) / 1.0.24 (2026-11-12) 카드 판 13종 한 단계씩 · 포털 자체 Pretendard SRI(CDN 판 통일 · SRI, 정밀검토 C2 · §25-6-82) / 1.0.23 (2026-11-12) 카드 판 35 · 36 · 38 · 40 · 31 · 39 · 30 · 33 · 34 한 단계씩(건물개요 원본 v1.3, 정밀검토 C10 · C4 · §25-6-80) / 1.0.22 (2026-11-12) 카드 판 30 · 35 · 39 · 33 6.1.1 · 31 6.1.2(화면 확대 허용 · 입력값 경고 표시, 정밀검토 B17 · B10 · §25-6-78 · 79) / 1.0.21 (2026-11-12) 카드 판 36 · 30 · 33 · 34 → 6.1 · 31 · 40 6.1.1(건물개요 공통 원본, 정밀검토 B5 · B6 · §25-6-76 · 77) / 1.0.20 (2026-11-12) 카드 판 31 열관류율 · 39 성능지표 · 32 해체감리 · 48 안전대가 → 6.1 · 43 편의시설 6.1.1(검색 설명 메타, 정밀검토 B15 · §25-6-75) / 1.0.19 (2026-11-12) 카드 판 40 주차장 → 6.1(제27조 표기 정리, 정밀검토 B13 · §25-6-74) / 1.0.18 (2026-11-12) 건축허가조사 및 검사조서(44) 추가 — 계산서 13종 · 인허가 6 · 건축법 행에 제27조 · 건축법 시행규칙 행 · 건축기본법 · 한국건축규정 행(§25-6-70) · 1.0.17 (2026-11-11) 카드 판 35 · 38 · 43 → 6.1(개정 메모 · 판 6.1, §25-6-68) · 근거표 건축법 · 시행령 2026-11-12 시행본 · 편의법 시행령 2026-11-10 · 1.0.16 (2026-11-09) 장애인 편의시설 v1.2.2(A4 인쇄 서명란 최하단 보완) · 1.0.15 (2026-11-09) 사용자 매뉴얼 Ver-1.1(계산서 12종 · 근거 13행 · 화면 재촬영) · 1.0.14 (2026-11-09) 장애인 편의시설 Ver 1.2(v1.2.1 — 증축 적용 범위 · 사용자 매뉴얼) · 매뉴얼 단추 표시(NO_MANUAL 해제) · 1.0.13 (2026-11-09) 장애인 편의시설 Ver 1.1(세부기준 그림 18) 반영 · 1.0.12 (2026-11-09) 장애인 편의시설 설치기준 검토(43) 추가 — 계산서 12종 · 인허가 5 · 장애인등편의법 행 · 매뉴얼 없는 도구는 매뉴얼 단추 생략(NO_MANUAL) / 1.0.11 (2026-11-09) 안전점검등 대가 산출기(48) 추가 — 계산서 11종 · 대가 5 · 시설물안전법 · 지침 고시 행 / 1.0.9 (2026-10-31) 생성기 동기화 — 24장 · 25-6 수정을 템플릿에 반영(출력 = 배포 index.html) / 종전 1.0.0 (2026-10-30) 신설 — 계산서 10종 · 분류 3 · 근거 법령 · 앱 설치 단추 · 사용자 매뉴얼 연결
CHECKED = "2026-11-25"          # 근거 조문 대조일
BASE = "https://manminkim-eng.github.io"

GROUPS = [
    ("permit", "인허가·법규", "용도변경 · 건폐율·용적률 · 일조 · 주차 · 편의시설 · 허가조서 · 설계검토 · 대지분석 · 마감재 · 착공 전 의무"),
    ("energy", "에너지",       "열관류율 · 에너지성능지표 · 인증 의무 판정"),
    ("fee",    "대가·감리·공기", "설계·감리 대가 · 해체감리 · 안전점검 대가 · 상주감리 · 공사기간 · 개략공사비 · LCC · VE · 매스 · 사업성"),
]

# no, group, name, en, repo, ver, accent, desc(정성 서술 — 수치 기재 금지), basis(근거 칩)
TOOLS = [
    ("35", "permit", "용도변경 판정", "Change of Use", "Change-of-Use", "6.1.17", "#f1cd7c",
     "현재 용도와 변경 용도의 시설군을 대조해 허가 · 신고 · 대장 기재변경 대상을 판정합니다.",
     ["건축법 제19조", "시행령 제14조"]),
    ("36", "permit", "건폐율 · 용적률", "Land Use", "Land-Use", "6.1.24", "#fbbf24",
     "용도지역과 전북 · 전남 · 충남 시 · 군의 도시·군계획조례 값으로 건폐율 · 용적률 한도를 계산하고, 건축주 간단 보기로 대지에 지을 수 있는 규모를 안내합니다.",
     ["국토계획법 제77조 · 제78조", "시행령 제84조 · 제85조", "도시·군계획조례"]),
    ("38", "permit", "일조 · 사선 제한", "Sunlight · Setback", "Architectural-line", "6.1.17", "#fb923c",
     "정북방향 인접 대지경계선 기준의 일조 높이 제한을 검토합니다.",
     ["건축법 제61조", "시행령 제86조", "건축조례"]),
    ("40", "permit", "부설주차장 법정대수", "Parking Lot Act", "Parking-Lot-Act", "6.1.22", "#facc15",
     "시설물 용도와 시설면적으로 부설주차장 법정 대수를 산정합니다.",
     ["주차장법 제19조", "시행령 제6조 · 별표 1", "주차장 조례"]),
    ("43", "permit", "장애인 편의시설", "Barrier-Free Facilities", "Barrier-Free-Facilities", "6.1.23", "#a3e635",
     "용도 · 규모 · 공사 구분으로 편의시설 설치 대상과 의무 · 권장 편의시설, BF 인증 의무를 판정합니다.",
     ["장애인등편의법 제7조 ~ 제10조의2", "시행령 별표 1 · 2", "시행규칙 별표 1"]),
    ("44", "permit", "건축허가 조서", "Building Permit Report", "Building-Permit-Report", "6.1.47", "#e8d3a6",
     "설계개요 PDF로 별지 제23호서식 조서와 한국건축규정 체크리스트를, 준공 설계개요로 별지 제24호서식 사용승인조서를 작성하고, 개요 값으로 답을 근거와 함께 먼저 제안하며, 세움터 · 협회 체크리스트 엑셀의 답을 불러옵니다.",
     ["건축법 제26조 · 제27조", "시행규칙 별표 5 · 별지 제23호 · 제24호서식", "한국건축규정 별표 2"]),
    ("49", "permit", "건축 설계검토", "Building Design Review", "Building-Design-Review", "6.1.21", "#fdba74",
     "층별 면적표 하나로 면적 산정 · 직통계단 · 피난계단 · 방화구획 · 승강기 대수를 한 번에 판정합니다.",
     ["시행령 제34조 · 제35조 · 제46조", "시행령 제89조 · 제90조 · 제119조", "피난방화규칙 · 설비규칙 별표 1의2"]),
    ("53", "permit", "대지분석", "Site Analysis", "Site-Analysis", "6.1.21", "#fcd34d",
     "지번 하나로 대지 경계 · 토지 개요 · 용도지역별 면적을 불러오고, 시 · 군 조례 값으로 최대 건축면적 · 연면적을 산정해 A4 대지분석서로 냅니다.",
     ["국토계획법 제77조 · 제78조 · 제84조", "시행령 제84조 · 제85조 · 제94조", "건축법 제44조 · 제46조"]),
    ("55", "permit", "마감재 비교", "Finishing Materials", "Finishing-Materials", "6.1.22", "#f59e0b",
     "외벽 · 내벽 · 바닥 · 천장 · 지붕 · 방수 · 창호 · 단열 마감재를 같은 분류끼리 나란히 비교하고, 조달청 단가와 함께 A4 비교표로 냅니다. 회원 전용(비밀번호)입니다.",
     ["건축법 시행령 제61조", "피난방화규칙 제24조", "조달청 가격정보"]),
    ("58", "permit", "착공 전 의무 판정", "Pre-Construction Duties", "Pre-Construction-Duties", "6.1.4", "#fda4af",
     "공사 구분 · 용도 · 규모 · 굴착깊이 · 공사비로 안전관리계획 · 소규모안전관리계획 · 유해위험방지계획서 · 품질관리계획 · 품질시험계획 · 지하안전평가 · 기술지도계약 대상을 한 번에 판정하고, 산업안전보건관리비를 계산해 A4 검토서로 냅니다.",
     ["건설기술 진흥법 제55조 · 제62조", "산업안전보건법 제42조 · 제72조 · 제73조", "지하안전법 제14조 · 제23조"]),
    ("31", "energy", "열관류율 검토", "U-Value Review", "u-value-app-", "6.1.21", "#34d399",
     "부위별 단열재 구성으로 열관류율을 계산해 지역별 기준과 대조합니다.",
     ["에너지절약설계기준 별표 1", "녹색건축법 제14조"]),
    ("39", "energy", "에너지성능지표(EPI)", "Energy Performance Index", "Energy-Performance-Index", "6.1.22", "#2dd4bf",
     "에너지절약계획서의 에너지성능지표 평점을 항목별로 산정합니다.",
     ["에너지절약설계기준 제15조", "녹색건축법 제14조"]),
    ("57", "energy", "인증 의무대상 판정", "Building Certification", "Building-Certification", "6.1.4", "#4ade80",
     "건축주 구분 · 용도 · 공사 종류 · 연면적으로 에너지 절약계획서 · 녹색건축 인증 · 제로에너지건축물 인증 · BEMS · 재생에너지 공급의무 · BF 인증 여섯 가지의 의무 여부를 한 번에 판정하고 A4 검토서로 냅니다.",
     ["녹색건축법 제14조 · 제16조 · 제17조", "재생에너지 촉진법 제12조", "편의증진법 제10조의2"]),
    ("30", "fee", "설계 · 감리 대가", "Architect Fee", "1architect-fee-app", "6.1.19", "#d8ac50",
     "공공발주사업의 건축사 설계 · 감리 대가를 공사비요율 방식으로 산출합니다.",
     ["건축사법 제19조의3", "건축사 대가기준(국토부 고시)", "엔지니어링사업대가의 기준"]),
    ("32", "fee", "해체공사 감리대가", "Demolition Supervision", "demolition-calc", "6.1.18", "#f87171",
     "해체공사비 요율과 실비정액가산 방식으로 해체공사 감리대가를 산출합니다.",
     ["건축물관리법 제31조 · 제32조", "해체감리 기준 제23조 · 별표 2"]),
    ("48", "fee", "안전점검 대가", "Safety Inspection Fee", "safety-inspection-fee", "6.1.17", "#f472b6",
     "건축물 안전점검 · 정밀안전진단 대가를 기준인원수 기반 정액적산방식으로 산출합니다.",
     ["시설물안전법 제37조", "지침 고시 제2026-444호 별표 22 ~ 27"]),
    ("33", "fee", "상주감리 대가", "Resident Supervision", "arch-supervision", "6.1.18", "#c084fc",
     "상주감리 대상 여부를 판정하고 감리원 배치에 따른 대가를 산출합니다.",
     ["건축법 제25조", "시행령 제19조 ⑤", "건축공사 감리세부기준"]),
    ("34", "fee", "공사기간 산정", "Construction Period", "construction-air", "6.1.23", "#60a5fa",
     "준비 · 비작업일 · 작업일 · 정리기간을 합산해 적정 공사기간을 산정합니다.",
     ["건설기술 진흥법 제45조의2", "공공 건설공사의 공사기간 산정기준"]),
    ("54", "fee", "개략공사비", "Construction Cost", "Construction-Cost", "6.1.19", "#eab308",
     "용도 · 연면적 · 구조 · 지역으로 조달청 공공건축물 공사비 실적에서 비슷한 사례를 골라 건설공사비지수로 환산하고, 개략공사비 범위와 A4 검토서를 냅니다. 회원 전용(비밀번호)입니다.",
     ["건축서비스산업 진흥법 제23조", "조달청 공공건축물공사비정보", "건설공사비지수"]),
    ("56", "fee", "LCC · VE 대안 비교", "LCC · VE Alternatives", "Life-Cycle-Cost", "6.1.16", "#ca8a04",
     "원안과 대안의 초기비 · 수선 교체 · 유지관리비 · 잔존가치를 현재가치 생애주기비용으로 비교하고, 가치점수 · 가치향상도와 함께 LCC 분석서 · 설계VE 제안서(별지 제7호 형식)로 냅니다. 회원 전용(비밀번호)입니다.",
     ["설계VE 지침 제54조 · 별지 제7호", "건설기술 진흥법 시행령 제75조", "공동주택관리법 시행규칙 별표 1"]),
    ("88", "fee", "매스 · 사업성 검토", "Mass · Feasibility", "Mass-Feasibility", "6.1.10", "#d6a85c",
     "전북 14개 · 충남 14개 · 전남 22개 시 · 군 조례로 근린생활시설 · 업무시설 · 다가구 · 다세대 신축의 매스 3안을 만들고, 주차 · 조경 · 일조와 총사업비 · 손익분기 매각가 · 수익률을 비교합니다. 회원 전용(비밀번호)입니다.",
     ["건축법 제61조 · 시행령 제86조", "국토계획법 제77조 · 제78조", "주차장법 시행령 별표 1"]),
]

NO_MANUAL = set()   # 사용자 매뉴얼 미제작 도구 — 카드 매뉴얼 단추 생략 (43 편의시설은 2026-11-09 매뉴얼 Ver-1.2 로 해제)

# 이름, 구분, 현행(번호 · 시행일), 관련 조문, 적용 도구 번호
LAWS = [
    ("건축법", "법률",
     "2026-11-12 시행(2027-01-01 대조)", "제16조(허가와 신고사항의 변경) · 제19조(용도변경) · 제25조(건축물의 공사감리) · 제26조(허용 오차) · 제27조(현장조사 · 검사 및 확인업무의 대행) · 제44조(대지와 도로의 관계) · 제46조(건축선의 지정) · 제61조(일조 등의 확보를 위한 건축물의 높이 제한) — 제16조 · 제26조 2026-11-27 대조 · 제44조 · 제46조 2026-11-30 대조", "33 · 35 · 38 · 44 · 53 · 88"),
    ("건축법 시행령", "대통령령",
     "2027-01-01 시행(2027-01-01 대조 — 제106조만 개정, 인용 조문 그대로)", "제14조(용도변경) · 제19조(공사감리) ⑤ · 제86조(일조 등의 확보를 위한 건축물의 높이 제한 — ① 삭제 · 구간 기준은 법 제61조①) · 제34조(직통계단의 설치) · 제35조(피난계단의 설치) · 제46조(방화구획 등의 설치) · 제89조(승용 승강기의 설치) · 제90조(비상용 승강기의 설치) · 제119조(면적 등의 산정방법) — 2026-11-26 대조 · 제12조(허가ㆍ신고사항의 변경 등) ③ — 2026-11-27 대조 · 제61조(건축물의 마감재료 등) — 2026-12-03 대조", "33 · 35 · 38 · 44 · 49 · 53 · 55 · 88"),
    ("건축물의 피난ㆍ방화구조 등의 기준에 관한 규칙", "국토교통부령",
     "2026-10-06 시행(2026-12-03 대조)", "제8조(직통계단의 설치기준) · 제9조(피난계단 및 특별피난계단의 구조) · 제14조(방화구획의 설치기준) · 제24조(건축물의 마감재료 등)", "49 · 55"),
    ("건축물의 설비기준 등에 관한 규칙", "국토교통부령",
     "2026-08-24 시행(2026-11-26 대조)", "제5조(승용승강기의 설치기준) · 제9조(비상용승강기를 설치하지 아니할 수 있는 건축물) · 별표 1의2(승용승강기의 설치기준)", "49"),
    ("건축법 시행규칙", "국토교통부령",
     "2026-02-27 시행(2026-11-27 대조)", "제20조(허용오차) · 별표 5(건축허용오차) · 제21조(현장조사 · 검사업무의 대행) ① · 별지 제23호서식(건축허가조사 및 검사조서) · 별지 제24호서식(사용승인조사 및 검사조서)", "44"),
    ("건축기본법 · 한국건축규정", "법률 · 고시",
     "법 2025-10-01 시행 · 고시 제2026-360호 2026-07-08 발령", "법 제25조(한국건축규정의 공고 등) · 고시 별표 2(체크리스트) — 조서 체크리스트는 세움터 견본(서식기준 제2024-206호)의 줄 · 선택지", "44"),
    ("국토의 계획 및 이용에 관한 법률 · 시행령", "법률 · 영",
     "법 2026-12-17 · 영 2027-01-01 시행(2027-01-01 대조 — 영은 제96조만 개정, 인용 조문 그대로)", "법 제77조(용도지역의 건폐율) · 제78조(용도지역에서의 용적률) · 제79조(용도지역 미지정 또는 미세분 지역에서의 행위 제한 등) · 제84조(둘 이상의 용도지역ㆍ용도지구ㆍ용도구역에 걸치는 대지에 대한 적용 기준) · 영 제84조 · 제85조 · 제86조(용도지역 미세분지역에서의 행위제한 등) · 제94조(2 이상의 용도지역ㆍ용도지구ㆍ용도구역에 걸치는 토지에 대한 적용기준) — 제79조 · 제84조 · 영 제86조 · 제94조 2026-11-30 대조", "36 · 53 · 88"),
    ("주차장법 · 시행령", "법률 · 영",
     "법 · 영 2026-08-28 시행", "법 제19조(부설주차장의 설치·지정) · 영 제6조(부설주차장의 설치기준) · 별표 1(2026-08-25 개정)", "40 · 88"),
    ("주차장법 시행규칙", "국토교통부령",
     "2026-07-27 시행(2027-01-01 대조)", "제3조(주차장의 주차구획) · 제11조(부설주차장의 구조ㆍ설비기준)", "88"),
    ("장애인ㆍ노인ㆍ임산부 등의 편의증진 보장에 관한 법률 · 시행령 · 시행규칙", "법률 · 영 · 규칙",
     "법 2026-11-12 · 영 2026-11-10 · 규칙 2026-07-02 시행", "법 제7조(대상시설) · 제8조(편의시설의 설치기준) · 제9조(시설주등의 의무) · 제10조의2(장애물 없는 생활환경 인증) · 영 제5조의2(장애물 없는 생활환경 인증 의무 시설의 범위) · 별표 1 · 2 · 2의2 · 2의3 · 규칙 별표 1(세부기준) — 영 제5조의2 2026-12-17 대조", "43 · 57"),
    ("녹색건축물 조성 지원법", "법률",
     "2026-09-18 시행", "제14조(에너지 절약계획서 제출) · 제16조(녹색건축의 인증) · 제17조(제로에너지건축물 인증) — 제16조 · 제17조 2026-12-17 대조", "31 · 39 · 57"),
    ("녹색건축물 조성 지원법 시행령", "대통령령",
     "2026-03-31 시행(2026-12-17 대조)", "제10조(에너지 절약계획서 제출 대상 등) · 제11조의3(녹색건축 인증대상 건축물) · 제12조(제로에너지건축물 인증 대상 건축물 등) · 별표 1", "57"),
    ("건축물의 에너지절약설계기준", "국토교통부 고시",
     "제2026-360호 · 2026-07-08 시행", "제3조(에너지절약계획서 제출 예외대상 등) · 제15조(에너지성능지표의 판정) · 별표 1(지역별 건축물 부위의 열관류율표) — 제3조 2026-12-17 대조", "31 · 39 · 57"),
    ("공공기관 에너지이용 합리화 추진에 관한 규정", "기후에너지환경부 고시",
     "2026-11-30 시행(2026-12-17 대조)", "제6조(신축건축물의 에너지이용 효율화 추진) ② — 건물에너지관리시스템(BEMS) 구축 · 설치확인", "57"),
    ("재생에너지 개발ㆍ이용ㆍ보급 촉진법 · 시행령", "법률 · 영",
     "법 2026-09-18 · 영 2026-11-17 시행(2026-12-17 대조)", "법 제12조(재생에너지사업에의 투자권고 및 재생에너지 이용의무화 등) ② · 영 제15조(재생에너지 공급의무 비율 등) · 별표 2", "57"),
    ("건축물관리법 · 건축물 해체계획서의 작성 및 감리업무 등에 관한 기준", "법률 · 고시",
     "법 2025-06-04 시행 · 고시 제2022-446호 2022-08-04 시행", "법 제31조(건축물 해체공사감리자의 지정 등) · 제32조(해체공사감리자의 업무 등) · 고시 제23조(감리대가 기준) · 별표 2", "32"),
    ("시설물의 안전 및 유지관리에 관한 특별법 · 시행령 · 시설물의 안전 및 유지관리 실시 등에 관한 지침", "법률 · 영 · 고시",
     "법 2026-08-28 · 영 2026-12-04 시행 · 고시 제2026-444호 2026-08-21 발령", "법 제7조(시설물의 종류) · 제37조(안전점검등 비용의 산정기준) · 고시 제55조 ~ 제62조(제6장 비용의 산정기준) · 별표 21 ~ 27 · 영 제4조(시설물의 종류) · 별표 1 — 법 제7조 · 영 제4조 2026-12-17 대조", "48 · 58"),
    ("건설기술 진흥법 · 시행령 · 시행규칙(안전 · 품질)", "법률 · 영 · 규칙",
     "법 2025-10-01 · 영 2026-06-09 · 규칙 2026-06-11 시행(2026-12-17 대조)", "법 제55조(건설공사의 품질관리) · 제62조(건설공사의 안전관리) · 제62조의2(소규모 건설공사의 안전관리) · 영 제89조(품질관리계획 등의 수립대상 공사) · 제98조(안전관리계획의 수립) · 제101조의2(가설구조물의 구조적 안전성 확인) · 제101조의5(소규모 건설공사 안전관리계획의 수립 등) · 규칙 제49조(품질관리계획 등을 수립할 필요가 없는 건설공사)", "58"),
    ("산업안전보건법 · 시행령", "법률 · 영",
     "법 · 영 2026-12-08 시행(2026-12-17 대조)", "법 제42조(유해위험방지계획서의 작성ㆍ제출 등) · 제72조(건설공사 등의 산업안전보건관리비 계상 등) · 제73조(건설공사의 산업재해 예방 지도) · 영 제42조(유해위험방지계획서 제출 대상) ③ · 제59조(기술지도계약 체결 대상 건설공사 및 체결 시기)", "58"),
    ("건설업 산업안전보건관리비 계상 및 사용기준", "고용노동부 고시",
     "제2025-11호 · 2025-02-12 시행(2026-12-17 대조)", "제4조(계상의무 및 기준) · 별표 1 · 별표 1의3 · 별표 3 · 별표 5", "58"),
    ("지하안전관리에 관한 특별법 · 시행령", "법률 · 영",
     "법 2025-05-27 · 영 2026-02-01 시행(2026-12-17 대조)", "법 제14조(지하안전평가의 실시 등) · 제23조(소규모 지하안전평가의 실시 등) · 영 제13조(지하안전평가 대상사업의 규모 등) · 별표 1", "58"),
    ("건축사법 · 공공발주사업에 대한 건축사의 업무범위와 대가기준", "법률 · 고시",
     "법 2026-09-18 시행 · 고시 2020-09-14 발령", "법 제19조의3(건축사의 업무범위 및 대가 기준)", "30 · 33"),
    ("엔지니어링산업 진흥법 · 엔지니어링사업대가의 기준", "법률 · 고시",
     "법 2026-06-03 시행 · 고시 2026-11-20 시행(제2026-124호)", "법 제31조(엔지니어링사업의 대가 기준 등)", "30"),
    ("건축공사 감리세부기준", "국토교통부 고시",
     "2024-07-10 발령", "건축법 제25조제8항 · 제9항에 따른 세부기준", "33"),
    ("건설기술 진흥법 · 공공 건설공사의 공사기간 산정기준", "법률 · 고시",
     "법 2025-10-01 시행 · 고시 2025-01-06 시행", "법 제45조의2(공사기간 산정기준)", "34"),
    ("건축서비스산업 진흥법", "법률",
     "2026-01-02 시행(2026-12-02 대조)", "제23조(공공건축 사업계획에 대한 사전검토 등) ② — 사업계획서의 공사비 초안 참고용, 공사비 수치 기준은 없음", "54"),
    ("설계공모, 기본설계 등의 시행 및 설계의 경제성 등 검토에 관한 지침 · 건설기술 진흥법 시행령", "국토교통부 고시 · 대통령령",
     "고시 2021-07-23 시행 · 영 2026-06-09 시행(2026-12-09 대조)", "고시 제2조제14호 · 제16호 · 제54조(설계VE 검토업무 절차 및 내용) ③ 제2호 · 별지 제7호 · 영 제75조(설계의 경제성등 검토)", "56"),
    ("공동주택관리법 시행규칙", "국토교통부령",
     "2026-07-30 시행(2026-12-09 대조)", "별표 1(장기수선계획의 수립기준) — 수선 주기 · 수선율 프리셋, 공동주택 외 용도는 참고값", "56"),
    ("예비타당성조사 수행 총괄지침", "기획예산처 훈령",
     "2026-05-29 시행(2026-12-09 대조)", "제50조(사회적 할인율) ① — 예타용 기준을 참고로 넣는 단추, 도구 할인율 기본값은 없음", "56"),
]

e = html.escape
import re
def nw(t):  # 날짜 · 고시 번호는 줄바꿈 금지
    return re.sub(r"(\d{4}-\d{2}-\d{2}|제\d{4}-\d+호)", r'<span class="nw">\1</span>', t)

def card(t):
    no, g, name, en, repo, ver, acc, desc, basis = t
    ver = ".".join(ver.split(".")[:2])   # 카드 판은 앞 두 자리(작업지시서 §25-6-19)
    chips = "".join(f'<span class="chip">{e(b)}</span>' for b in basis)
    return f'''
    <a class="tcard" data-g="{g}" href="../{repo}/" style="--acc:{acc}" aria-label="{e(name)} 계산서 열기">
      <div class="tc-top"><span class="tc-dot" aria-hidden="true"></span><span class="tc-no">A · {no}</span><span class="tc-ver">Ver {ver}</span></div>
      <h3 class="tc-name">{e(name)}</h3>
      <div class="tc-en">{e(en)}</div>
      <p class="tc-desc">{e(desc)}</p>
      <div class="tc-chips" aria-label="근거 기준">{chips}</div>
      <div class="tc-foot">
        {'<span class="tc-man" role="link" tabindex="0" data-href="../' + repo + '/manual/">사용자 매뉴얼</span>' if no not in NO_MANUAL else '<span></span>'}
        <span class="tc-go">계산서 열기 <span class="arw" aria-hidden="true">→</span></span>
      </div>
    </a>'''

def group(gid, gname, gsub):
    items = [t for t in TOOLS if t[1] == gid]
    return f'''
  <section class="grp" id="g-{gid}" data-g="{gid}">
    <div class="grp-hd"><span class="grp-tag">{e(gname)}</span><span class="grp-sub">{e(gsub)}</span><span class="grp-n">{len(items)} tools</span></div>
    <div class="grid">{"".join(card(t) for t in items)}
    </div>
  </section>'''

# 2026-11-27 모바일 표시 — 조문은 « · » 단위 칩, 적용 도구 번호는 도구 링크(글자 · 순서는 LAWS 그대로, 화면 641px 이상은 표 모양 그대로)
def _split_arts(a):
    out, buf, depth, i, dash = [], "", 0, 0, False   # dash: 괄호 밖 « — » 붙임 설명이 이 칩에 시작됨
    while i < len(a):
        c = a[i]
        if c in "(（": depth += 1
        elif c in ")）": depth = max(0, depth - 1)
        if depth == 0 and a.startswith(" — ", i): dash = True
        if depth == 0 and a.startswith(" · ", i):
            rest = a[i + 3:]
            keep = (re.match(r"제\d+[항호]", rest)                                   # 「제25조제8항 · 제9항」
                    or (re.match(r"\d+(의\d+)?(\s|$|\()", rest) and not re.match(r"\d\d \d\d \d\d", rest))   # 「별표 1 · 3 · 5」(KDS 코드는 나눔)
                    or (dash and not buf.endswith("대조")))                      # 「— 제16조 · 제26조 … 대조」 붙임 설명
            if not keep:
                out.append(buf); buf = ""; dash = False; i += 3; continue
        buf += c; i += 1
    out.append(buf)
    return out
def arts(a):
    return '<span class="sep"> · </span>'.join(f'<span class="art">{e(x)}</span>' for x in _split_arts(a))
_REPO = {t[0]: t[4] for t in TOOLS}
def tools(t):
    nums = [x.strip() for x in t.split("·")]
    return '<span class="sep"> · </span>'.join(f'<a class="tno" href="../{_REPO[x]}/" aria-label="{x}번 계산서 열기">{x}</a>' if x in _REPO else e(x) for x in nums)

law_rows = "".join(f'''
        <tr><th scope="row">{e(n)}</th><td class="kind">{e(k)}</td><td class="cur">{nw(e(d))}</td><td class="arts">{arts(a)}</td><td class="num tools">{tools(t)}</td></tr>''' for n, k, d, a, t in LAWS)

tabs = f'<button class="tab on" data-tab="all" role="tab" aria-selected="true">전체 <span class="tn">{len(TOOLS)}</span></button>' + "".join(
    f'<button class="tab" data-tab="{g}" role="tab" aria-selected="false">{e(n)} <span class="tn">{sum(1 for t in TOOLS if t[1]==g)}</span></button>' for g, n, _ in GROUPS)

VER2 = ".".join(VER.split(".")[:2])   # 화면 하단 판은 두 자리
page = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARCHITECT KIM MANMIN · 건축 계산서 통합 포털</title>
<!-- 링크 미리보기(네이버 · 카카오 · SNS) — 2026-10-30 전수 정비 -->
<link rel="canonical" href="https://manminkim-eng.github.io/arch-portal/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MANMIN ENGINEERING">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="ARCHITECT KIM MANMIN · 건축 계산서 통합 포털">
<meta property="og:description" content="건축 계산서 통합 포털 — 인허가·법규 · 에너지 · 대가·감리·공기 {len(TOOLS)}종 계산서와 근거 법령·기준 안내 | Architect Kim Manmin">
<meta property="og:url" content="https://manminkim-eng.github.io/arch-portal/">
<meta property="og:image" content="https://manminkim-eng.github.io/arch-portal/og-card.jpg">
<meta property="og:image:secure_url" content="https://manminkim-eng.github.io/arch-portal/og-card.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ARCHITECT KIM MANMIN · 건축 계산서 통합 포털">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="ARCHITECT KIM MANMIN · 건축 계산서 통합 포털">
<meta name="twitter:description" content="건축 계산서 통합 포털 — 인허가·법규 · 에너지 · 대가·감리·공기 {len(TOOLS)}종 계산서와 근거 법령·기준 안내 | Architect Kim Manmin">
<meta name="twitter:image" content="https://manminkim-eng.github.io/arch-portal/og-card.jpg">
<meta name="description" content="건축 계산서 통합 포털 — 인허가·법규 · 에너지 · 대가·감리·공기 {len(TOOLS)}종 계산서와 근거 법령·기준 안내 | Architect Kim Manmin">
<meta name="theme-color" content="#14110b">
<meta name="color-scheme" content="dark">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="건축포털">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css" integrity="sha384-ei/b2Mz3F5J8nqTvpKS89CkzDCuD7Cc+/F+OsaPUKItzHgLNKnGq3rjtYq/B7RnO" crossorigin="anonymous">
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="./assets/fonts/manmin-fonts.css"><!-- 로컬 폴백 폰트 -->
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{
  /* MANMIN 4개 통합포털 공통 글자 크기 (2026-10-30 절충안 · 소방 규격 기반) */
  --fs-badge:10.5px;--fs-cap:11.5px;--fs-sm:12.5px;--fs-desc:13px;--fs-body:14px;
  --fs-sec:16px;--fs-card:17px;--fs-stat:20px;--fs-title:clamp(16px,2.4vw,22px);--fs-brand:clamp(22px,4vw,42px);
  --bg:#0b1220;--bg-card:#121c30;--bg-deep:#080d18;
  --line:#1e2e50;--line2:#2a4070;
  --t-high:#f2f5ff;--t-body:#c2d0ec;--t-sub:#8aa2c8;
  --mech:#d8ac50;--mech-lt:#f1cd7c;--gold:#d8ac50;--gold-lt:#f1cd7c;
  --f-kr:'Pretendard Variable',Pretendard,-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans KR','Noto Sans KR Local',sans-serif;
  --f-mono:'JetBrains Mono','Pretendard Variable',Pretendard,'Noto Sans KR','Noto Sans KR Local',Consolas,monospace;
  --radius:12px;--shadow:0 4px 20px rgba(0,0,0,.35);
}}
html{{scroll-behavior:smooth;-webkit-text-size-adjust:100%}}
body{{font-family:var(--f-kr);background:var(--bg);color:var(--t-body);line-height:1.7;-webkit-font-smoothing:antialiased;overflow-x:hidden;min-height:100vh}}
.bg{{position:fixed;inset:0;z-index:0;pointer-events:none;
  background-image:linear-gradient(rgba(216,172,80,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(216,172,80,.035) 1px,transparent 1px),
  radial-gradient(ellipse 90% 50% at 50% -10%,rgba(120,90,40,.30),transparent 65%);background-size:40px 40px,40px 40px,100% 100%}}
.wrap{{position:relative;z-index:1;max-width:1120px;margin:0 auto;padding:0 24px 80px}}
a{{color:inherit}}
:focus-visible{{outline:2px solid var(--gold);outline-offset:3px}}

/* HEADER */
.hd{{padding:52px 0 8px;text-align:center}}
.pill{{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border:1px solid var(--line2);border-radius:999px;font-size:var(--fs-cap);color:var(--mech-lt);background:rgba(216,172,80,.06);font-weight:600}}
.pill i{{width:7px;height:7px;border-radius:50%;background:#4ade80;box-shadow:0 0 0 3px rgba(74,222,128,.18)}}
.brand{{display:flex;align-items:center;justify-content:center;gap:18px;margin:22px 0 14px;flex-wrap:wrap}}
.brand img{{width:72px;height:72px;border-radius:14px;border:1px solid var(--line2)}}
.brand-t{{text-align:left}}
.brand-e{{font-family:var(--f-kr);font-size:var(--fs-cap);letter-spacing:.3em;color:var(--mech-lt);text-transform:uppercase;font-weight:600}}
.brand-n{{font-family:'Orbitron',sans-serif;font-weight:900;font-size:var(--fs-brand);letter-spacing:.06em;color:var(--t-high);line-height:1.1}}
.ttl{{font-size:var(--fs-title);font-weight:700;letter-spacing:-.03em;color:var(--t-high);line-height:1.25}}
.ttl b{{color:var(--mech-lt);font-weight:900}}
.lead{{margin:12px auto 0;max-width:640px;font-size:var(--fs-body);color:var(--t-body)}}
.hline{{width:120px;height:2px;margin:26px auto 0;background:linear-gradient(90deg,transparent,var(--mech),transparent)}}

/* STATS */
.stats{{display:grid;grid-template-columns:repeat(5,1fr);gap:1px;margin:30px 0 26px;background:var(--line);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden}}
.st{{background:var(--bg-card);padding:16px 12px;text-align:center}}
.st-n{{font-family:'Orbitron',sans-serif;font-weight:900;font-size:var(--fs-stat);color:var(--t-high)}}
.st-l{{font-size:var(--fs-cap);color:var(--t-sub)}}

/* TABS */
.tabs{{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin-bottom:30px}}
.tab{{font:600 var(--fs-body) var(--f-kr);color:var(--t-sub);background:var(--bg-card);border:1px solid var(--line2);border-radius:999px;min-height:44px;padding:0 18px;cursor:pointer;display:inline-flex;align-items:center;gap:8px;transition:.2s}}
.tab:hover{{color:var(--t-high);border-color:var(--mech)}}
.tab.on{{color:#0b1220;background:var(--mech-lt);border-color:var(--mech-lt);font-weight:700}}
.tn{{font-family:var(--f-mono);font-size:var(--fs-cap);opacity:.8}}
.tab-law{{text-decoration:none}}
.tab-man{{border-color:#9cc3f5;color:#c8dcf8}}.tab-man:hover{{border-color:#c8dcf8;color:var(--t-high)}}

/* GROUP */
.grp{{margin-bottom:40px}}
.grp-hd{{display:flex;align-items:center;gap:12px;margin-bottom:16px;flex-wrap:wrap}}
.grp-tag{{font-weight:800;color:var(--t-high);font-size:var(--fs-sec);padding-left:12px;border-left:3px solid var(--mech)}}
.grp-sub{{font-size:var(--fs-sm);color:var(--t-sub)}}
.grp-n{{margin-left:auto;font-family:var(--f-mono);font-size:var(--fs-cap);color:var(--t-sub)}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}}

/* CARD */
.tcard{{position:relative;display:flex;flex-direction:column;background:var(--bg-card);border:1px solid var(--line);border-radius:var(--radius);padding:22px 22px 18px;text-decoration:none;box-shadow:var(--shadow);transition:transform .22s,border-color .22s,box-shadow .22s;overflow:hidden}}
.tcard::before{{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,var(--acc),transparent);opacity:.85}}
.tcard:hover{{transform:translateY(-4px);border-color:var(--acc);box-shadow:0 12px 32px rgba(0,0,0,.45)}}
.tc-top{{display:flex;align-items:center;gap:8px;margin-bottom:12px}}
.tc-dot{{width:9px;height:9px;border-radius:50%;background:var(--acc)}}
.tc-no{{font-family:var(--f-mono);font-size:var(--fs-badge);letter-spacing:.08em;color:var(--t-sub)}}
.tc-ver{{margin-left:auto;font-family:var(--f-mono);font-size:var(--fs-badge);color:var(--t-sub);border:1px solid var(--line2);border-radius:6px;padding:1px 7px}}
.tc-name{{font-size:var(--fs-card);font-weight:800;letter-spacing:-.01em;color:var(--t-high);line-height:1.35}}
.tc-en{{font-family:var(--f-mono);font-size:var(--fs-cap);letter-spacing:.06em;color:var(--t-sub);text-transform:uppercase;margin-top:2px}}
.tc-desc{{margin:12px 0 14px;font-size:var(--fs-desc);line-height:1.75;flex:1}}
.tc-chips{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:16px}}
.chip{{font-size:var(--fs-cap);color:var(--t-body);background:var(--bg-deep);border:1px solid var(--line2);border-radius:6px;padding:3px 8px}}
.tc-foot{{display:flex;align-items:center;gap:10px;border-top:1px solid var(--line);padding-top:12px}}
.tc-man{{font-size:var(--fs-cap);color:var(--mech-lt);min-height:44px;display:inline-flex;align-items:center;cursor:pointer;text-decoration:underline;text-underline-offset:3px}}
.tc-man:hover{{color:var(--gold-lt)}}
.tc-go{{margin-left:auto;font-size:var(--fs-body);font-weight:700;color:var(--t-high)}}
.arw{{display:inline-block;transition:transform .22s}}
.tcard:hover .arw{{transform:translateX(4px)}}
.grp.off{{display:none}}

/* LAW */
.law{{margin-top:12px;scroll-margin-top:20px}}
.law-hd{{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:12px}}
.law-hd h2{{font-size:var(--fs-sec);font-weight:800;color:var(--t-high);letter-spacing:-.02em}}
.law-hd span{{font-size:var(--fs-sm);color:var(--t-sub)}}
.tbl-wrap{{overflow-x:auto;border:1px solid var(--line);border-radius:var(--radius);background:var(--bg-card)}}
table{{width:100%;border-collapse:collapse;font-size:var(--fs-sm);min-width:760px}}
th,td{{padding:12px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}
thead th{{background:var(--bg-deep);color:var(--t-sub);font-weight:500;font-size:var(--fs-cap);white-space:nowrap}}
tbody th{{color:var(--t-high);font-weight:700}}
tbody tr:last-child th,tbody tr:last-child td{{border-bottom:0}}
td.num{{font-family:var(--f-mono);font-size:var(--fs-sm);white-space:nowrap}}
td.cur{{font-family:var(--f-mono);font-size:var(--fs-sm);min-width:150px;word-break:keep-all}}
.nw{{white-space:nowrap}}
td.kind{{white-space:nowrap;font-size:var(--fs-sm);color:var(--t-sub)}}
tbody th{{min-width:170px}}
.note{{margin-top:14px;padding:14px 16px;border:1px solid var(--line2);border-left:3px solid var(--gold);border-radius:var(--radius);background:rgba(216,172,80,.05);font-size:var(--fs-sm)}}
.note b{{color:var(--gold-lt)}}
.note a{{color:var(--mech-lt)}}
.law a.tno{{color:inherit;text-decoration:none}}
.law a.tno:hover{{color:var(--pa-lt);text-decoration:underline}}
/* 2026-11-27 휴대폰(640px 이하) — 근거 표를 법령별 카드로(글자 그대로, 표시만) */
@media (max-width:640px){{
  .law .tbl-wrap{{overflow:visible;border:0;background:transparent}}
  .law table{{min-width:0;display:block}}
  .law thead{{display:none}}
  .law tbody{{display:grid;gap:10px}}
  .law tbody tr{{display:block;background:var(--bg-card);border:1px solid var(--line);border-left:3px solid var(--pa);border-radius:var(--radius);padding:14px 14px 12px}}
  .law tbody th,.law tbody td{{display:block;padding:0;border:0;min-width:0;white-space:normal}}
  .law tbody th{{font-size:var(--fs-body);line-height:1.45;word-break:keep-all;margin-bottom:6px}}
  .law tbody td:nth-of-type(1){{display:inline-block;font-family:var(--f-kr);font-size:var(--fs-cap);color:var(--pa-lt);border:1px solid var(--line2);border-radius:6px;padding:1px 7px;margin:0 6px 6px 0}}
  .law tbody td:nth-of-type(2){{display:inline;font-family:var(--f-kr);font-size:var(--fs-cap);color:var(--t-sub);word-break:keep-all}}
  .law tbody td:nth-of-type(2) .nw{{font-family:var(--f-mono)}}
  .law td.arts{{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px;font-size:var(--fs-sm);line-height:1.55}}
  .law td.arts .sep,.law td.tools .sep{{display:none}}
  .law td.arts .art{{background:var(--bg-deep);border:1px solid var(--line2);border-radius:6px;padding:3px 8px;word-break:keep-all}}
  .law td.tools{{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:10px;padding-top:10px;border-top:1px dashed var(--line)}}
  .law td.tools::before{{content:"적용 도구";font:600 var(--fs-cap) var(--f-kr);color:var(--t-sub);margin-right:4px}}
  .law a.tno{{font:700 var(--fs-sm) var(--f-mono);min-width:44px;min-height:44px;display:inline-flex;align-items:center;justify-content:center;border-radius:8px;color:var(--pa-lt);background:rgba(var(--pa-rgb),.12);border:1px solid rgba(var(--pa-rgb),.35)}}
}}

/* FOOTER */
.ft{{margin-top:48px;padding-top:22px;border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:var(--fs-sm);color:var(--t-sub)}}
.ft a{{color:var(--mech-lt)}}
.ft .mono{{font-family:var(--f-mono)}}

/* 앱 설치 */
.tab-inst{{font-weight:700}}
.tab-inst svg{{width:15px;height:15px;flex-shrink:0}}
.pwa-bar{{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:40;width:min(560px,calc(100% - 32px));display:flex;align-items:center;gap:12px;
  padding:12px 14px;background:var(--bg-card);border:1px solid var(--line2);border-left:3px solid var(--gold);border-radius:var(--radius);box-shadow:0 12px 32px rgba(0,0,0,.5)}}
.pwa-bar img{{width:40px;height:40px;border-radius:8px;flex-shrink:0}}
.pwa-bar-t{{flex:1;min-width:0;font-size:var(--fs-cap);line-height:1.5}}
.pwa-bar-t b{{display:block;color:var(--t-high);font-size:var(--fs-body)}}
.pwa-bar button,.ios-x,.ios-ok{{font:600 var(--fs-sm) var(--f-kr);min-height:44px;padding:0 14px;border-radius:8px;cursor:pointer}}
.pwa-yes,.ios-ok{{background:var(--gold);color:#0b1220;border:0}}
.pwa-yes:hover,.ios-ok:hover{{background:var(--gold-lt)}}
.pwa-no,.ios-x{{background:transparent;color:var(--t-sub);border:1px solid var(--line2)}}
.pwa-no:hover,.ios-x:hover{{color:var(--t-high);border-color:var(--mech)}}
.ios-guide{{position:fixed;inset:0;z-index:50;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(5,9,18,.72)}}
.ios-box{{width:min(440px,100%);background:var(--bg-card);border:1px solid var(--line2);border-radius:var(--radius);box-shadow:0 16px 48px rgba(0,0,0,.6);padding:22px 22px 18px}}
.ios-box h2{{font-size:var(--fs-body);font-weight:800;color:var(--t-high);margin-bottom:12px}}
.ios-box ol{{list-style:none;counter-reset:s;display:grid;gap:10px;margin-bottom:12px}}
.ios-box li{{counter-increment:s;display:flex;gap:10px;align-items:flex-start;font-size:var(--fs-desc)}}
.ios-box li::before{{content:counter(s);flex-shrink:0;width:24px;height:24px;border-radius:50%;background:var(--mech);color:#0b1220;font:700 var(--fs-cap) var(--f-mono);display:flex;align-items:center;justify-content:center;margin-top:1px}}
.ios-box li svg{{width:16px;height:16px;vertical-align:-3px;color:var(--mech-lt)}}
.ios-note{{font-size:var(--fs-sm);color:var(--t-sub);border-top:1px solid var(--line);padding-top:10px;margin-bottom:14px}}
.ios-act{{display:flex;gap:8px;justify-content:flex-end}}
[hidden]{{display:none!important}}

/* 5단계 반응형 */
@media (max-width:1240px){{.wrap{{max-width:100%}}}}
@media (max-width:1024px){{.grid{{grid-template-columns:repeat(2,1fr)}}}}
@media (max-width:760px){{.stats{{grid-template-columns:repeat(3,1fr)}}.st:nth-child(n+4){{grid-column:span 1}}}}
@media (max-width:640px){{
  .wrap{{padding:0 16px 64px}}.hd{{padding-top:36px}}
  .grid{{grid-template-columns:1fr}}
  .stats{{grid-template-columns:repeat(2,1fr)}}.st:last-child{{grid-column:1/-1}}
  .brand img{{width:56px;height:56px}}
  .tab{{min-height:48px}}.tc-man{{min-height:48px}}
  .grp-n{{margin-left:0;width:100%}}
  .ft a{{display:inline-flex;align-items:center;min-height:48px}}
  .pwa-bar{{bottom:12px;flex-wrap:wrap}}.pwa-bar img{{display:none}}.pwa-bar-t{{flex-basis:100%}}
  .pwa-bar button,.ios-x,.ios-ok{{min-height:48px;flex:1}}
}}
@media (max-width:480px){{.brand-e{{letter-spacing:.2em}}.tabs{{justify-content:flex-start}}}}
@media (max-width:400px){{.tcard{{padding:18px 16px 14px}}}}
@media (prefers-reduced-motion:reduce){{*{{transition:none!important;scroll-behavior:auto!important}}}}
@media print{{.bg,.tabs,.pwa-bar,.ios-guide{{display:none!important}}body{{background:#fff;color:#111}}.tcard,.tbl-wrap,.st{{background:#fff;box-shadow:none;break-inside:avoid}}
  .tc-name,.ttl,.law-hd h2,tbody th,.st-n,.brand-n{{color:#111}}.grp.off{{display:block}}}}

/* 모바일 최소 11px 하한 (2026-10-30 · 4개 포털 공통) */
@media (max-width:640px){{:root{{--fs-badge:11px}}}}

/* ══ 4개 통합포털 헤더·버튼 통일 (2026-10-30) — 구조·치수는 공통, 색상만 포털별 ══ */
:root{{--pa:#d8ac50;--pa-lt:#f1cd7c;--pa-deep:#785a28;--pa-rgb:216,172,80;--bg:#110e08;--bg-card:#1a1610;--bg-deep:#0b0905;--line:#3a3020;--line2:#55452a;--t-body:#d4cbb8;--t-sub:#a89a80;}}
.hd{{padding:52px 0 0}}
.pill{{gap:7px;padding:5px 16px 5px 12px;border:1px solid rgba(var(--pa-rgb),.28);background:rgba(var(--pa-rgb),.08);color:var(--pa-lt);letter-spacing:.1em;text-transform:uppercase;margin-bottom:16px;line-height:1.4}}
.pill i{{background:var(--pa);box-shadow:none;animation:mmPulse 2.2s ease infinite}}
@keyframes mmPulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
.brand{{gap:20px;margin:0 0 20px}}
.brand img{{width:80px;height:80px;border-radius:16px;object-fit:cover;border:1px solid rgba(var(--pa-rgb),.2);box-shadow:0 4px 24px rgba(0,0,0,.5),0 0 0 1px rgba(var(--pa-rgb),.08)}}
.brand-e{{color:var(--pa);letter-spacing:.16em;margin-bottom:4px;line-height:1.4}}
.brand-n{{letter-spacing:.06em;line-height:1;background:linear-gradient(140deg,var(--pa-lt) 0%,var(--pa) 40%,var(--pa-deep) 100%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;color:transparent}}
.ttl{{color:var(--t-body);letter-spacing:.02em;line-height:1.25;margin-bottom:8px}}
.ttl b{{color:var(--pa);font-weight:700}}
.lead{{margin:0 auto 36px;max-width:560px;line-height:1.85;color:var(--t-sub)}}
.hline{{width:auto;height:1px;margin:0 0 40px;background:linear-gradient(90deg,transparent,rgba(var(--pa-rgb),.35),transparent)}}
.stats{{gap:10px;margin:0 0 44px;background:none;border:0;border-radius:0;overflow:visible}}
.st{{border:1px solid var(--line);border-radius:12px;padding:14px 8px}}
.st-n{{color:var(--pa);line-height:1;margin-bottom:6px}}
.st-l{{font-weight:600;line-height:1.4}}
.tabs{{gap:6px;margin-bottom:32px}}
.tab{{background:transparent;border:1px solid rgba(var(--pa-rgb),.35);color:var(--t-sub);padding:0 22px;gap:6px;letter-spacing:.02em}}
.tab:hover{{color:var(--t-high);border-color:rgba(var(--pa-rgb),.6)}}
.tab.on{{background:var(--pa-deep);border-color:var(--pa);color:#fff;box-shadow:0 0 20px rgba(var(--pa-rgb),.4)}}
.tn{{display:inline-flex;align-items:center;justify-content:center;min-width:18px;height:18px;padding:0 5px;border-radius:100px;background:rgba(255,255,255,.18);font-family:var(--f-kr);font-weight:800;opacity:1;line-height:1}}
.tab.on .tn{{background:rgba(255,255,255,.25)}}
.tab-man{{border-color:rgba(255,255,255,.28);color:#e2e8f0}}
.tab-man:hover{{border-color:rgba(255,255,255,.5);color:#fff}}
.tcard{{border-radius:18px}}
.tc-man{{position:relative;min-height:28px;padding:0 11px;border-radius:999px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);color:#e2e8f0;font-weight:800;text-decoration:none;white-space:nowrap}}
.tc-man:hover,.tc-man:focus-visible{{background:rgba(255,255,255,.14);color:#fff}}
.tc-go{{width:32px;height:32px;flex-shrink:0;display:inline-flex;align-items:center;justify-content:center;border-radius:8px;background:rgba(255,255,255,.08);background:color-mix(in srgb,var(--acc) 14%,transparent);color:var(--acc);font-size:0}}
.tc-go .arw{{font-size:var(--fs-body);font-weight:700}}
@media (max-width:640px){{
  .brand img{{width:64px;height:64px}}
  .tab{{min-height:48px}}
  .tc-man{{min-height:28px}}
  .tc-man::after{{content:"";position:absolute;left:0;right:0;top:50%;height:44px;transform:translateY(-50%)}}
}}
@media (max-width:480px){{.brand-e{{letter-spacing:.16em}}}}
@media (prefers-reduced-motion:reduce){{.pill i{{animation:none}}}}
@media print{{.brand-n{{-webkit-text-fill-color:#111;color:#111;background:none}}.tab-man{{color:#111}}}}
</style>
</head>
<body>
<div class="bg" aria-hidden="true"></div>
<div class="wrap">

<header class="hd">
  <div class="pill"><i aria-hidden="true"></i>근거 조문 대조 {CHECKED} · 국가법령정보</div>
  <div class="brand">
    <img src="icons/icon-192.png" alt="ARCHITECT KIM MANMIN 로고" width="72" height="72">
    <div class="brand-t"><div class="brand-e">Architect</div><div class="brand-n">KIM MANMIN</div></div>
  </div>
  <h1 class="ttl">건축 <b>계산서 통합 포털</b></h1>
  <p class="lead">인허가·법규 · 에너지 · 대가·감리·공기 계산서 {len(TOOLS)}종을 한곳에서 열고, 계산서마다 적용한 근거 법령과 고시를 확인합니다.</p>
  <div class="hline" aria-hidden="true"></div>
</header>

<div class="stats">
  <div class="st"><div class="st-n">{len(TOOLS)}</div><div class="st-l">인허가 {sum(t[1]=="permit" for t in TOOLS)} · 에너지 {sum(t[1]=="energy" for t in TOOLS)} · 대가 {sum(t[1]=="fee" for t in TOOLS)}</div></div>
  <div class="st"><div class="st-n">{len(LAWS)}</div><div class="st-l">근거 법령 · 고시</div></div>
  <div class="st"><div class="st-n">조례</div><div class="st-l">지자체 값 반영</div></div>
  <div class="st"><div class="st-n">PWA</div><div class="st-l">오프라인 지원</div></div>
  <div class="st"><div class="st-n">A4</div><div class="st-l">계산서 인쇄</div></div>
</div>

<nav class="tabs" role="tablist" aria-label="분류">
  {tabs}
  <a class="tab tab-law" href="#law">근거 법령·고시</a>
  <a class="tab tab-law tab-man" href="./manual/" target="_blank" rel="noopener" aria-label="포털 사용자 매뉴얼 (새 창)">사용자 매뉴얼</a>
  <button class="tab tab-man tab-inst" id="pwa-inst" type="button" hidden aria-label="이 포털을 앱으로 설치"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="M7 10l5 5 5-5"/><path d="M5 21h14"/></svg>앱 설치</button>
</nav>
{"".join(group(*g) for g in GROUPS)}

<section class="law" id="law">
  <div class="law-hd"><h2>근거 법령 · 고시</h2><span>대조일 {CHECKED} · 국가법령정보(LawMCP) 기준</span></div>
  <div class="tbl-wrap">
    <table>
      <thead><tr><th scope="col">법령 · 기준</th><th scope="col">구분</th><th scope="col">현행</th><th scope="col">관련 조문 · 코드</th><th scope="col">적용 도구</th></tr></thead>
      <tbody>{law_rows}
      </tbody>
    </table>
  </div>
  <p class="note"><b>안내</b> — 이 포털은 계산서별 근거와 시행일만 안내합니다. 수치 기준(요율 · 한도 · 이격거리 · 주차대수 등)은 각 계산서의 산출근거표에서 확인하십시오. 건폐율 · 용적률 · 주차대수 · 일조 이격거리는 해당 지방자치단체 조례 값을 함께 확인하십시오.</p>
  <p class="note"><b>개정 시행</b> — 「건축법」 제61조제1항(일조 등의 확보를 위한 건축물의 높이 제한)이 법률 제21880호(2026-08-11 공포)로 개정되어 <b>2026-11-12</b>부터 시행되었습니다. 시행 이후 건축허가를 신청(건축위원회 심의 신청 포함)하거나 건축신고를 하는 경우부터 적용됩니다(부칙 제1조 단서 · 제4조). 조문 원문은 <a href="https://www.law.go.kr/법령/건축법" target="_blank" rel="noopener">국가법령정보센터</a>에서 확인하십시오.</p>
</section>

<footer class="ft">
  <span>© 2026 김만민 건축사 · (주)대성건축사사무소 · 무단 복제 · 재배포 금지 — <a href="{BASE}/KIMMANMIN/" target="_blank" rel="noopener">MANMIN 홈페이지</a></span>
  <span class="mono">ARCH PORTAL · Ver {VER2}</span>
</footer>
</div>

<div class="pwa-bar" id="pwa-bar" role="region" aria-label="앱 설치 안내" hidden>
  <img src="icons/icon-96.png" alt="" width="40" height="40">
  <div class="pwa-bar-t"><b>건축 포털을 앱으로 설치</b>홈 화면에서 바로 열고, 오프라인에서도 포털을 볼 수 있습니다.</div>
  <button class="pwa-no" id="pwa-no" type="button">닫기</button>
  <button class="pwa-yes" id="pwa-yes" type="button">설치</button>
</div>

<div class="ios-guide" id="ios-guide" role="dialog" aria-modal="true" aria-labelledby="ios-t" hidden>
  <div class="ios-box">
    <h2 id="ios-t">아이폰 · 아이패드에서 설치</h2>
    <ol>
      <li><span>화면 아래(아이패드는 위)의 <b>공유</b> 단추 <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3"/><path d="M7 8l5-5 5 5"/><path d="M5 12v8h14v-8"/></svg>를 누릅니다.</span></li>
      <li><span>목록에서 <b>홈 화면에 추가</b>를 고른 뒤 <b>추가</b>를 누릅니다.</span></li>
    </ol>
    <p class="ios-note">설치되는 범위는 이 포털입니다. 카드에서 연 계산서는 앱 안의 브라우저 창으로 열리며, 계산서도 앱으로 쓰려면 각 계산서 화면에서 같은 방법으로 설치합니다.</p>
    <div class="ios-act"><button class="ios-ok" id="ios-ok" type="button">확인</button></div>
  </div>
</div>

<script>
(function(){{
  var tabs=document.querySelectorAll('.tab[data-tab]'),grps=document.querySelectorAll('.grp');
  tabs.forEach(function(t){{t.addEventListener('click',function(){{
    var k=t.getAttribute('data-tab');
    tabs.forEach(function(x){{var on=x===t;x.classList.toggle('on',on);x.setAttribute('aria-selected',on?'true':'false');}});
    grps.forEach(function(g){{g.classList.toggle('off',k!=='all'&&g.getAttribute('data-g')!==k);}});
  }});}});
  function go(el,ev){{ev.preventDefault();ev.stopPropagation();window.open(el.getAttribute('data-href'),'_blank','noopener');}}
  document.querySelectorAll('.tc-man').forEach(function(m){{
    m.addEventListener('click',function(ev){{go(m,ev);}});
    m.addEventListener('keydown',function(ev){{if(ev.key==='Enter'||ev.key===' ')go(m,ev);}});
  }});
  if('serviceWorker' in navigator){{window.addEventListener('load',function(){{navigator.serviceWorker.register('./sw.js').catch(function(){{}});}});}}

  /* 앱 설치 — 지원 브라우저: beforeinstallprompt · 아이폰/아이패드: 안내 상자 · 설치된 앱 화면: 숨김 */
  var inst=document.getElementById('pwa-inst'),bar=document.getElementById('pwa-bar'),
      yes=document.getElementById('pwa-yes'),no=document.getElementById('pwa-no'),
      ios=document.getElementById('ios-guide'),iosOk=document.getElementById('ios-ok'),dp=null,last=null;
  var standalone=(window.matchMedia&&matchMedia('(display-mode: standalone)').matches)||navigator.standalone===true;
  var isIOS=/iPad|iPhone|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
  function ss(k,v){{try{{if(v===undefined)return sessionStorage.getItem(k);sessionStorage.setItem(k,v);}}catch(e){{return null;}}}}
  function showBar(){{if(standalone||ss('ap-inst-bar'))return;setTimeout(function(){{if(!standalone&&(dp||isIOS))bar.hidden=false;}},2000);}}
  function hideAll(){{inst.hidden=true;bar.hidden=true;}}
  function openIOS(){{last=document.activeElement;bar.hidden=true;ios.hidden=false;iosOk.focus();}}
  function closeIOS(){{ios.hidden=true;if(last&&last.focus)last.focus();}}
  function doInstall(){{
    if(dp){{bar.hidden=true;dp.prompt();dp.userChoice.then(function(c){{if(c.outcome==='accepted')hideAll();dp=null;if(c.outcome!=='accepted')inst.hidden=true;}});}}
    else if(isIOS){{openIOS();}}
  }}
  if(!standalone){{
    window.addEventListener('beforeinstallprompt',function(e){{e.preventDefault();dp=e;inst.hidden=false;showBar();}});
    if(isIOS){{inst.hidden=false;showBar();}}
  }}
  window.addEventListener('appinstalled',function(){{dp=null;hideAll();}});
  inst.addEventListener('click',doInstall);yes.addEventListener('click',doInstall);
  no.addEventListener('click',function(){{bar.hidden=true;ss('ap-inst-bar','1');}});
  iosOk.addEventListener('click',closeIOS);
  ios.addEventListener('click',function(e){{if(e.target===ios)closeIOS();}});
  document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&!ios.hidden)closeIOS();}});
}})();
</script>
</body>
</html>
'''
if __name__ == "__main__":   # 2026-10-31 — runpy.run_path(매뉴얼 생성기)로 읽힐 때는 쓰지 않음
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "index.html")
    # 2026-11-25 헤더 고정 — 67.개발자료[헤더고정] inject.py 가 넣은 MM-HEADER 구간은 다시 생성해도 그대로 둔다(구간은 inject.py 로만 고침)
    import re as _re
    _old = open(out, encoding="utf-8").read() if os.path.exists(out) else ""
    _m = _re.search(r"<!-- MM-HEADER:BEGIN v[\d.]+ -->.*?<!-- MM-HEADER:END -->", _old, _re.S)
    if _m:
        _i = page.rfind("</body>")
        if _i < 0: raise SystemExit("MM-HEADER 보존: 생성 결과에 </body> 없음 — 중단(헤더 고정 구간을 넣을 자리 없음)")
        page = page[:_i] + _m.group(0).replace("\r\n", "\n") + "\n" + page[_i:]
    # 2026-12-17 설치 안내 — 74.개발자료[설치공통] inject.py 가 넣은 MM-INSTALL 구간도 그대로 둔다(</head> 앞)
    _n = _re.search(r"<!-- MM-INSTALL:BEGIN v[\d.]+ -->.*?<!-- MM-INSTALL:END -->", _old, _re.S)
    if _n:
        _j = page.find("</head>")
        if _j < 0: raise SystemExit("MM-INSTALL 보존: 생성 결과에 </head> 없음 — 중단")
        page = page[:_j] + _n.group(0).replace("\r\n", "\n") + "\n" + page[_j:]
    # 2026-12-29 공통 구간 보존(§25-6-265, 구조토목 생성기와 같은 코드) — MM-FONT · MM-FONT-PRINT(77.개발자료[글꼴통일]) · MM-INSTALL(74.개발자료[설치공통])도 각 inject.py 가 넣은 구간을 그대로 둔다
    _f = [_re.search(r"<!-- %s:BEGIN v[\d.]+ -->.*?<!-- %s:END -->" % (k, k), _old, _re.S) for k in ("MM-FONT", "MM-FONT-PRINT")]
    if all(_f):
        _pl = _re.search(r'<link rel="stylesheet" href="https://cdn\.jsdelivr\.net/gh/orioncactus/pretendard@[^"]+"[^>]*>\n', page)
        if not _pl: raise SystemExit("MM-FONT 보존: 생성 결과에 Pretendard 링크 없음 — 중단")
        page = page[:_pl.start()] + "\n".join(x.group(0).replace("\r\n", "\n") for x in _f) + "\n" + page[_pl.end():]
    open(out, "w", encoding="utf-8", newline="\n").write(page)   # 2026-11-29 LF 출력(1.0.44 배포본과 같게)
    print("written", os.path.getsize(out), "bytes ·", len(TOOLS), "tools ·", len(LAWS), "laws")
