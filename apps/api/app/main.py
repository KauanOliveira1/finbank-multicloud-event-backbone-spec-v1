"""
Spec trace:
- Rule IDs: MCB-001, MCB-002, MCB-003, MCB-004, MCB-005
- Contracts: OpenAPI, AsyncAPI
- Docs: 02-functional-spec, 03-technical-architecture, 24-executable-baseline
"""

import logging

from fastapi import FastAPI

from apps.api.app.api.routes.event_processing import router as processing_router
from apps.api.app.api.routes.health import router as health_router
from apps.api.app.api.routes.ordering import router as ordering_router
from apps.api.app.api.routes.replay import router as replay_router
from apps.api.app.api.routes.transactions import router as tx_router

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
)

app = FastAPI(title="FinBank Multi-Cloud Event Backbone API", version="1.0.0")
app.include_router(health_router)
app.include_router(tx_router, prefix="/transactions", tags=["transactions"])
app.include_router(
    processing_router, prefix="/event-processing", tags=["event-processing"]
)
app.include_router(replay_router, prefix="/replay-jobs", tags=["replay"])
app.include_router(ordering_router, prefix="/accounts", tags=["ordering"])
