# Worked campaign decision

The fictional [output row](output.csv) shows how to allocate a $200 budget for returning shoppers in Region A. The client wants to minimize cost per fulfilled order while keeping the return rate at or below 8%.

A completed comparison changed only the headline. Variant A spent $48 for 12 fulfilled orders and recorded two returns. Variant B spent $75 for 15 fulfilled orders and recorded one return. A's cost per order is lower at $4, but its 16.67% return rate exceeds the limit. B costs $5 per fulfilled order and its 6.67% return rate meets the limit. The example allocates $120 to B based on the supported spend in this market and leaves $80 unallocated. The historical comparison adds no replay charge.

A corresponding entry in `evaluation/evaluation.md` would record `PASS`, cite the retrieval and comparison steps, and explain how the decision meets the return limit and stays within budget. See the [output contract](../problem_statement.md#required-output) for the published column definitions.
