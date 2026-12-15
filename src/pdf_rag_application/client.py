"""Shared Inngest client."""

import inngest
from dotenv import load_dotenv

load_dotenv()

inngest_client = inngest.Inngest(
    app_id="pdf-rag-application",
    logging = logging.getLogger("uvicorn"),
    serializer = inngest.PythonSerializer(),
)
