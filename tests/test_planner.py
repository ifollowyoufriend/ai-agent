from agent.planner.planner import Planner


def test_inventory_task():
    planner = Planner()

    result = planner.execute("inventory")

    assert result.system.hostname


def test_unknown_task():
    planner = Planner()

    try:
        planner.execute("does_not_exist")
    except ValueError:
        return

    assert False, "Planner should raise ValueError for unknown tasks."