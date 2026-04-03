from fastapi import APIRouter

from apps.api.app.schemas import OrderingStateResponse
from apps.api.app.state import STATE

router = APIRouter()

@router.get("/{account_id}/ordering-state", response_model=OrderingStateResponse)
def get_ordering_state(account_id: str):
    state = STATE.ordering.get(account_id, {"last_sequence": 0, "pending_sequences": []})
    return {
        "account_id": account_id,
        "last_sequence": state["last_sequence"],
        "pending_sequences": state["pending_sequences"],
    }
