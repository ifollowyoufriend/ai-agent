from pathlib import Path
import shutil

from agent.models.proposal import Proposal
from agent.tools.test_runner import run_tests


class Workspace:
    """Manages agent artifacts and workspace state."""

    def __init__(self) -> None:
        self.artifacts = Path(".artifacts")
        self.artifacts.mkdir(exist_ok=True)

    def save_proposal(
        self,
        proposal: Proposal,
    ) -> None:
        """Save the latest proposal artifacts."""

        (self.artifacts / "proposal.py").write_text(
            proposal.generated_code,
            encoding="utf-8",
        )

        (self.artifacts / "proposal.diff").write_text(
            proposal.diff,
            encoding="utf-8",
        )

    def apply_proposal(
        self,
        proposal: Proposal,
    ) -> tuple[bool, str]:
        """Apply a proposal and validate it."""

        target = Path(proposal.target_file)
        backup = self.artifacts / f"{target.name}.bak"

        shutil.copy2(target, backup)

        target.write_text(
            proposal.generated_code,
            encoding="utf-8",
        )

        passed, output = run_tests()

        if not passed:
            self.restore_backup(target, backup)

        return passed, output

    def restore_backup(
        self,
        target: Path,
        backup: Path,
    ) -> None:
        """Restore a file from its backup."""

        shutil.copy2(backup, target)