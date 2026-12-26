from mujoco_playground import registry
from mujoco_playground.config import manipulation_params

env_cfg = registry.get_default_config("PandaPickCube")
print(env_cfg.reward_config.scales)
print(manipulation_params.rsl_rl_config("PandaPickCube").to_dict())