import annual
import lit_no
import lit_no_w
import lit_op
from events import event
from weeks import week_event

events: list[tuple[int, int, int, week_event | event]] = [
    (2028, 1, 1, lit_no.MOTHER_OF_GOD),
    (2028, 1, 2, lit_no_w.C2),
    (2028, 1, 2, lit_no.C_SUN_2),
    (2028, 5, 8, annual.pope_election(2025, 2028)),
    (2028, 5, 18, annual.pope_inauguration(2025, 2028)),
    (2028, 1, 1, lit_op.CO_8),
]
