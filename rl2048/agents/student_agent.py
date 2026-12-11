"""Agent template with REINFORCE as its default."""
from agents.reinforce_agent import ReinforceAgent


class StudentAgent(ReinforceAgent):
    def act(self, state, action_mask, training=False):
        # ActionResult.info can carry data for the learning update.
        return super().act(state, action_mask, training)

    def observe(self, transition):
        # The transition carries both action masks and separate termination flags.
        return super().observe(transition)

    def learn(self):
        return super().learn()

    # Include any additional networks in save and load.
