from agent.runtime.approval import Approval
from agent.runtime.context import Context
from agent.runtime.memory import Memory
from agent.runtime.planner import Planner
from agent.runtime.reviewer import Reviewer
from agent.runtime.router import Router
from agent.runtime.validator import Validator
from agent.runtime.workspace import Workspace


class Runtime:
    """Owns the modular runtime components used by the agent.

    TODO: Gradually migrate orchestration responsibilities into this class while
    preserving the behavior of the existing CLI and engine.
    """

    def __init__(
        self,
        planner: Planner | None = None,
        context: Context | None = None,
        router: Router | None = None,
        validator: Validator | None = None,
        reviewer: Reviewer | None = None,
        workspace: Workspace | None = None,
        approval: Approval | None = None,
        memory: Memory | None = None,
    ) -> None:
        # TODO: Wire these components into the existing execution flow.
        self.planner = planner or Planner()
        self.context = context or Context()
        self.router = router or Router()
        self.validator = validator or Validator()
        self.reviewer = reviewer or Reviewer()
        self.workspace = workspace or Workspace()
        self.approval = approval or Approval()
        self.memory = memory or Memory()
