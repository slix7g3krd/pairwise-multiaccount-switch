import pytest
import desktop.multiaccount as mod

CASES = [
    ("mac_account_partition", (1,)),
    ("mac_notify_route", (1,)),
    ("mac_cache_clear", (1,)),
    ("mac_single_logout", (1,)),
    ("mac_login_choose", (1,)),
    ("mac_state_rebuild", (1,)),
    ("load_multiaccount", (1,)),
    ("build_multiaccount", (1,)),
    ("render_multiaccount", (1,)),
    ("validate_multiaccount", (1,)),
    ("metrics_multiaccount", (1,)),
    ("audit_multiaccount", (1,)),
    ("fallback_multiaccount", (1,)),
    ("determinism_multiaccount", (1,)),
    ("replay_multiaccount", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
