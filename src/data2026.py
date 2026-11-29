import annual
import lit_no
import lit_no_w
import lit_op
from events import event, mem
from weeks import week_event

# Only include events that overlap with the week of 2027-01-01.
events: list[tuple[int, int, int, week_event | event]] = [
    (2026, 12, 27, lit_no_w.C2),
    (2026, 12, 27, lit_no.HOLY_FAMILY),
    (2026, 12, 27, mem(lit_op.CO_SUN, lit_op.JOHN)),
    (2026, 12, 28, lit_no.HOLY_INNOCENTS),
    (2026, 12, 28, mem(lit_op.HOLY_INNOCENTS, lit_op.CO)),
    (2026, 12, 29, lit_no.CO),
    (2026, 12, 29, lit_no.THOMAS_BECKET),
    (2026, 12, 29, mem(lit_op.CO, lit_op.THOMAS_BECKET)),
    (2026, 12, 30, lit_no.CO),
    (2026, 12, 30, lit_op.CO),
    (2026, 12, 31, lit_no.CO),
    (2026, 12, 31, lit_no.SYLVESTER),
    (2026, 12, 31, mem(lit_op.CO, lit_op.SYLVESTER)),
    (2026, 5, 8, annual.pope_election(2025, 2026)),
    (2026, 5, 18, annual.pope_inauguration(2025, 2026)),
]
