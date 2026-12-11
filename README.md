# Learning to Play 2048 with Afterstate TD

2048 강화학습 수업 프로젝트입니다. 타일을 밀고 합친 직후, 새 타일이 생기기 전의 보드(afterstate)를 평가하는 모델을 학습했습니다. 최종 모델 `R401g2M`은 6칸 n-tuple 네 개와 보드의 8가지 대칭을 사용합니다. 한 판이 끝나면 역순으로 TD 업데이트를 하고, 16384부터 별도 가중치 표를 사용합니다.

## 평가 결과

과제 환경에서 설정마다 100판을 평가했습니다. 시드는 2026~2125입니다.

| 설정 | 평균 점수 | 16384 도달 | 32768 도달 |
|---|---:|---:|---:|
| [CNN DQN](rl2048/outputs/dqn_cnn_eval/episodes.csv) | 1,677.9 | 0/100 | 0/100 |
| [REINFORCE](rl2048/outputs/reinforce_eval/episodes.csv) | 2,409.0 | 0/100 | 0/100 |
| [고정 순서 Left → Down → Up → Right](rl2048/outputs/exp/B3_fixed_LDUR_eval/episodes.csv) | 2,873.9 | 0/100 | 0/100 |
| [R401g2M · 탐색 없음](rl2048/outputs/exp/R401g2M_eval/episodes.csv) | 215,703.9 | 39/100 | 0/100 |
| [R401g2M · Expectimax 깊이 1](rl2048/outputs/exp/R401g2MS1L_eval/episodes.csv) | 283,203.7 | 67/100 | 1/100 |
| [R401g2M · Expectimax 깊이 2](rl2048/outputs/exp/R401g2MS2L_eval/episodes.csv) | **306,055.2** | **78/100** | 1/100 |

두 탐색 설정은 같은 가중치를 사용했습니다. 타일 생성 확률은 플레이 기록에서 추정했습니다. 깊이 2의 평균 점수는 탐색 없이 평가했을 때보다 41.9% 높았습니다. 고정 순서는 같은 평가 시드에서 24개를 비교해 골랐습니다.

## 코드와 로그

| 파일 | 내용 |
|---|---|
| [nt6.py](research_log/scripts/nt6.py) | 최종 모델 학습과 Expectimax 평가 |
| [learn_spawn_model.py](research_log/scripts/learn_spawn_model.py) | 플레이에서 타일의 값과 생성 위치 확률 추정 |
| [rl2048](rl2048/) | 2048 환경, DQN·REINFORCE, 공통 평가 코드 |
| [experiments.csv](research_log/experiments.csv) | 실험별 설정, 점수, 결과 폴더 경로 |
| [R401 학습 로그](rl2048/outputs/exp/R401/train_log.csv) | 학습 중 점수와 타일 도달률 |
| [실험 로그 안내](research_log/README.md) | 내부 평가, 후속 실험, 평가 명령 |

## 실행

저장소 루트에서 실행합니다. Python 3.12에서 확인했습니다.

```bash
python -m pip install -r rl2048/requirements.txt numba
python research_log/scripts/nt6.py --selftest
python rl2048/evaluate.py --baseline greedy --episodes 100
```
