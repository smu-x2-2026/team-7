# 7조 개발 가이드

## 우리 팀 기준

| 항목 | 정한 것 |
|---|---|
| 만드는 방식 | Next.js(App Router), TypeScript, Tailwind CSS로 웹을 만들고 **Vercel**로 배포한다. |
| DB | DB는 꼭 필요할 때만 쓴다. 쓸 때는 **PostgreSQL**로 하고 Neon이나 Supabase에 만든다. 다른 종류의 DB를 섞지 않는다. |
| KEY | `.env.local`에 직접 적기. Git, 보드, 채팅방에 올리지 않기 |
| AI 기능 | 지금은 내 컴퓨터에서 클로드 키로. 배포용 KEY는 나중에 연결 |
| 읽을 데이터 | 엑셀이나 JSON으로 바꿔 `data/`에 넣고 함께 배포 |
| 앱을 원하면 | 웹을 다 만든 뒤 플러터로 감싸기 |

## 처음 한 번 준비하기

1. 저장소를 내 컴퓨터로 받아요. 이미 받았다면 최신 내용을 다시 받아요(`git pull`).
2. [Node.js](https://nodejs.org) LTS를 설치해요.
3. 저장소 폴더에서 클로드 코드를 열어요. `CLAUDE.md`의 규칙을 자동으로 읽어요.
4. `prompts.md`의 0단계부터 하나씩 붙여 넣어요.

## KEY 넣는 방법

1. `.env.example`을 복사해 이름을 `.env.local`로 바꿔요.
2. `=` 뒤에 KEY를 **직접** 적어요. AI와의 대화창에는 붙여 넣지 않아요.
3. `git status`를 실행해 `.env.local`이 보이지 않으면 안전해요.
4. 실수로 올렸다면 지우는 것으로는 부족해요. **KEY를 바로 새로 발급**하고 예전 것은 없애요.

## Vercel에 배포하기

1. 내 컴퓨터에서 `npm run build`가 끝까지 되는지 먼저 확인해요.
2. [Vercel](https://vercel.com)에 GitHub 계정으로 들어가 이 저장소를 연결해요. 조직 저장소가 보이지 않거나 유료 안내가 나오면 결제하지 말고 강사에게 알려 주세요.
3. 필요한 KEY는 Vercel의 환경변수(Environment Variables)에 직접 넣어요.
4. 나온 주소를 휴대폰으로 열어 보고 수업 보드의 결과물 칸에 넣어요.

## PostgreSQL이 필요한 때

브라우저 저장이나 JSON으로 충분하면 DB를 만들지 않아요. **다른 기기에서도 같은 데이터를 보거나, 여러 사람이 함께 쓸 때** 필요해요.

- **Neon:** DB만 필요할 때
- **Supabase:** 로그인이나 사진 저장도 함께 필요할 때

둘 다 PostgreSQL이라 표 구조(`db/schema.sql`)를 그대로 옮길 수 있어요.
