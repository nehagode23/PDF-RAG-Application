"""FastAPI app that serves the Inngest functions."""

import fastapi
import inngest.fast_api

from .client import inngest_client
from .functions import functions

app = fastapi.FastAPI()
inngest.fast_api.serve(app, inngest_client, functions)
