"""Shared Inngest client."""

import logging

import inngest
from dotenv import load_dotenv

load_dotenv()

inngest_client = inngest.Inngest(
    app_id="pdf-rag-application",
    logger=logging.getLogger("uvicorn"),
    serializer=inngest.PydanticSerializer(),
)
