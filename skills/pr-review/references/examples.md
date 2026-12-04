# Review Body Examples

Bodies as posted, in Korean. The names, commits, and files are made up; the shape is what to follow.

## Approve with two suggestions

```markdown
a1b2c3d 기준으로 확인했으며, 필수 수정 사항은 없습니다. 아래는 제안과 확인 질문입니다.

#### 1. README 설정 표의 옛 키 이름 (필수는 아니지만 이 PR 에서 맞추면 좋겠습니다)

- `config.py` 에서 `CACHE_TTL` 이 `CACHE_TTL_SECONDS` 로 바뀌었는데, README 의 설정 표는 아직 옛 이름입니다.
- 이 레포에서는 설정 키를 바꾸는 커밋이 README 표를 함께 고쳐 왔습니다(4f5e6d7, 8a9b0c1).

#### 2. 옛 키를 한 릴리스 동안 읽을지 확인 부탁드립니다 (후속으로 다뤄도 됩니다)

- 지금은 옛 키 `CACHE_TTL` 만 설정된 환경에서 값이 기본값 300 으로 조용히 바뀝니다.
- 의도적으로 옛 키를 지원하지 않으신 것인지, 아니면 누락된 것인지 확인 부탁드립니다.
  - 옛 키를 지원하는 경우: 한 릴리스 동안 경고 로그와 함께 옛 키를 읽습니다.
  - 지원하지 않는 경우: 릴리스 노트에 키 변경을 적어야 합니다.

이미 배포된 설정 파일에 옛 키가 남아 있으면, 업그레이드 뒤 캐시 만료 시간이 사용자 모르게 바뀝니다. 따라서 릴리스 노트를 쓰기 전에는 어느 쪽인지 정하는 것이 필요합니다.
```

## Comment with a required item

```markdown
d4e5f6a 기준으로 확인했으며, 업로드 실패를 성공으로 끝내는 경로는 이 PR 에서 고쳐야 할 것 같습니다.

- `scripts/publish.sh` 42행이 `upload … || true` 라서, 업로드가 실패해도 잡이 성공으로 끝납니다.
- 재현: 저장소 토큰을 비운 채 `make publish` 를 실행하면 403 이 출력되지만 종료 코드는 0 입니다.
- 이어지는 `release` 잡이 이 결과를 보고 태그를 만들어, 파일 없는 릴리스가 생깁니다.

`|| true` 를 빼고, 재시도가 필요하면 같은 파일의 `retry` 함수(28행)를 써 주시면 좋겠습니다.
```

## Later round with nothing new

```markdown
9f8e7d6 기준으로 다시 확인했으며, 필수 수정 사항은 없습니다.
```
