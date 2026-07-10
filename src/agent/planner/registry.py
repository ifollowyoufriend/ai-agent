from agent.tools.docs import read_docs
from agent.tools.inventory import collect_inventory


TASKS = {
    "inventory": collect_inventory,
    "read_docs": read_docs,
}