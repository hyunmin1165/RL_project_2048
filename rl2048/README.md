# 2048 환경과 기준 모델

`env.py`는 학습과 평가에 공통으로 쓰는 2048 환경입니다. `agents/`에 DQN과 REINFORCE, `baselines.py`에 Random과 Greedy가 있습니다. Greedy는 이번 수의 병합 점수가 가장 큰 방향을 고릅니다.

## 실행

`rl2048/`에서 실행합니다. 기존 결과가 있는 경우 새 출력 경로를 사용합니다.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python train.py --config config.json --output ../outputs/new_dqn
python evaluate.py --checkpoint ../outputs/new_dqn/final.pt --output ../outputs/new_dqn_eval
```

DQN MLP와 REINFORCE는 각각 `configs/dqn_mlp.json`, `configs/reinforce.json`으로 학습할 수 있습니다.

평가는 기본 100판입니다. 점수는 게임에서 얻은 원점수를 사용하며, 제한 수에 도달해 중단된 판은 집계에서 제외합니다. `outputs/validation_*`은 짧은 실행으로 학습과 평가를 확인한 기록입니다. 발표 결과는 [저장소 README](../README.md)에 있습니다.

CNN 구조는 [Navjinder Virdee의 2048 프로젝트](https://github.com/navjindervirdee/2048-deep-reinforcement-learning)를 참고했습니다. 원본 MIT 고지를 [LICENSE](LICENSE)에 남겼습니다.
