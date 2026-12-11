"""Entry point for the Are the Campaigns Working? starter."""

from pathlib import Path


DATASET = Path(__file__).resolve().parents[1] / "dataset"
KICKOFF_FILES = (
    "marketing_request.csv",
    "archive/campaign_controls.sqlite",
    "archive/creative_versions.sqlite",
    "ads.sqlite",
    "case_scopes.sqlite",
    "archive/booking_revisions.sqlite",
    "delivery_report.sqlite",
    "ab_tests.sqlite",
    "archive/outcome_reports.sqlite",
)
KICKOFF_DIRECTORIES = ("campaign_briefs", "media", "evaluation")


def main() -> None:
    missing = [name for name in KICKOFF_FILES if not (DATASET / name).is_file()]
    missing.extend(
        f"{name}/" for name in KICKOFF_DIRECTORIES if not (DATASET / name).is_dir()
    )
    if missing:
        files = "\n".join(f"  dataset/{name}" for name in missing)
        raise SystemExit(f"Add the kickoff dataset at the repository root. Missing:\n{files}")

    raise SystemExit(
        "Kickoff paths found. Implement the agent and evaluator, "
        "then connect them here to generate output.csv."
    )


if __name__ == "__main__":
    main()
