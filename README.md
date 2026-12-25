# 韓国語ステップ (kankokustep.com)

일본인 한국어 학습자를 위한 한일 대역 학습 사이트입니다. GitHub Pages(Jekyll)로 운영합니다.

## 폴더 구조

| 위치 | 내용 |
|---|---|
| `_posts/` | 글 파일. 이름은 `YYYY-MM-DD-영문슬러그.md` |
| `_drafts/0000-template.md` | 글 견본 (사이트에 공개되지 않음) |
| `assets/audio/글번호/` | 단락별 mp3 (`0001-01.mp3`, `0001-02.mp3` …) |
| `assets/images/글번호/` | 글에 들어가는 이미지 |
| `index.html` | 메인 페이지 |
| `hajimete/index.html` | はじめての韓国語 (글 목록) |
| `about.md` / `privacy-policy.md` / `contact.md` | 운영자 정보 / 개인정보처리방침 / 문의 |
| `_config.yml` | 사이트 설정 (애드센스 게시자 ID는 `adsense_client`에 입력) |
| `CNAME` | 독자 도메인 kankokustep.com |

글 번호는 난이도별로 따로 매깁니다.

- 初級: `number: "0032"` → 화면에 `No.0032`, 폴더와 파일은 `0032/0032-01.mp3`
- 入門(ハングル入門): `lesson: 4` → 화면에 `第4回`, 폴더와 파일은 `n04/n04-01.mp3`

## 깃허브 페이지 설정

1. 저장소 Settings → Pages → Source: `Deploy from a branch`, Branch: `main` / `(root)`
2. Custom domain: `kankokustep.com` 입력 → DNS 확인 후 `Enforce HTTPS` 체크
3. 도메인 DNS(가비아 등)에 A 레코드 4개 `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` 와 `www` CNAME → `hcsclub.github.io`
