# 실험 로그

[experiments.csv](experiments.csv)에 실험별 설정, 평균 점수, 타일 도달률이 있습니다. `train_dir`와 `eval_dir`는 저장소 루트 기준입니다. `episodes.csv`에는 한 판씩 점수와 최대 타일을 기록했고, `summary.json`에는 전체 결과를 집계했습니다.

| 파일 | 내용 |
|---|---|
| [R401 학습 로그](../rl2048/outputs/exp/R401/train_log.csv) / [설정](../rl2048/outputs/exp/R401/config.json) | 최종 모델 체크포인트가 나온 학습 실행 |
| [타일 생성 모델](../rl2048/outputs/exp/spawn_model/model_1000.json) | 평가 환경에서 1,000판을 플레이해 추정한 값 |
| [R402 내부 평가](../rl2048/outputs/exp/plan_eval/R402d2_summary.md) | 보조 패턴 모델과 최종 모델의 깊이 2 비교 |
| [fixed_orders.csv](fixed_orders.csv) | 고정 방향 우선순위 24개 비교 |
| [speed_mt.csv](speed_mt.csv) / [search_cost.csv](search_cost.csv) | 스레드 수별 학습 속도와 탐색 비용 |

보조 패턴 모델 `R402g15M`의 [깊이 2 과제 평가](../rl2048/outputs/exp/R402g15MS2L_eval/episodes.csv) 평균은 332,357.6점입니다. 별도 3,000판 비교에서도 평균이 더 높았고, 32768 도달은 `R402g15M` 2판, `R401g2M` 73판이었습니다. 발표에서는 `R401g2M`을 최종 모델로 사용했습니다.

## 최종 모델 평가

아래 명령에는 `R401/weights_g2000000.npy`가 필요합니다. 가중치와 학습 재개용 배열은 파일 크기 때문에 Git에서 제외했습니다. 평가 기록과 타일 생성 모델 JSON은 포함합니다. 이미 기록된 평가 폴더를 덮어쓰지 않도록 새 ID를 사용합니다.

```bash
python research_log/scripts/nt6.py evalofficial --id rerun_R401g2M --weights rl2048/outputs/exp/R401/weights_g2000000.npy --workers 6
python research_log/scripts/nt6.py evalofficial --id rerun_R401g2MS2L --weights rl2048/outputs/exp/R401/weights_g2000000.npy --depth 2 --workers 6 --max-steps 50000 --spawn-model rl2048/outputs/exp/spawn_model/model_1000.json
```
