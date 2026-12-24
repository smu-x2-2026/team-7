---
paths:
  - "app/**"
  - "src/**"
  - "components/**"
---

# 화면을 만들 때

- 서버에서 할 일(KEY 사용, DB, 외부 API)은 서버 코드에만 둔다. `"use client"` 파일에서 부르지 않는다.
- KEY 이름 앞에 `NEXT_PUBLIC_`을 붙이면 누구나 볼 수 있다. 비밀값에는 절대 붙이지 않는다.
- 색, 글자 크기, 간격은 `docs/4-ui/design-principles.md`와 Tailwind 설정을 따른다.
- 버튼과 입력칸은 키보드로도 쓸 수 있어야 한다. 색만으로 뜻을 구분하지 않는다.
- `prototype/`의 HTML은 참고만 하고 통째로 붙여 넣지 않는다. 화면과 로직을 나눠 옮긴다.
