"""Demo function used to verify the dev server wiring."""

import inngest

from ..client import inngest_client


@inngest_client.create_function(
    fn_id="RAG: Ingest PDF",
    trigger=inngest.TriggerEvent(event="app/ingest_pdf"),
)
async def ingest_pdf(ctx: inngest.Context) -> str:
    pdf_url = ctx.event.data.get("pdf_url", "world")
    return f"Processing PDF: {pdf_url}..."
