"""Demo function used to verify the dev server wiring."""

import inngest

from ..client import inngest_client


@inngest_client.create_function(
    fn_id="hello",
    trigger=inngest.TriggerEvent(event="app/hello"),
)
async def hello(ctx: inngest.Context) -> str:
    name = ctx.event.data.get("name", "world")
    return f"Hello, {name}!"
