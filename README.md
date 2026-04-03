# FinBank Multi-Cloud Event Backbone

**Version:** 1.0.0  
**Status:** Executable Specification / Portfolio-Ready MVP

A production-grade executable specification demonstrating an event-driven multi-cloud backbone for financial services. Built with contract-first design, TDD, and operational resilience principles.

## What This Project Is

This is a **near-executable baseline** for a banking platform distributed across on-premise, AWS, and Azure. It demonstrates how to build an event backbone capable of:

- Transporting critical transaction events between multi-cloud domains
- Controlling latency via partition strategy, compression, timeout, and batching decisions
- Surviving failures with outbox pattern, retries, replay, and systematic recovery
- Maintaining per-account ordering with out-of-order message handling
- Handling duplicates through idempotency and explicit event deduplication
- Providing observable, auditable traces for engineering, risk, and operations

## What Is Implemented

### Core Capabilities

| Capability | Implementation |
|------------|----------------|
| Transaction Intake | FastAPI endpoint with publish profile calculation |
| Event Processing | Classification into accepted/deferred/duplicate |
| Ordering Control | Per-account sequence state with backlog handling |
| Duplicate Detection | Event ID registry with O(1) lookup |
| Replay Jobs | Job creation + execution against in-memory outbox |
| Authorization | Role-based replay eligibility (operator/sre/platform-admin) |
| Observability | Structured logging + metrics endpoint |

### API Endpoints

- `GET /health` - Service health status
- `GET /metrics` - Operational metrics (transactions, duplicates, deferred, replay stats, outbox size)
- `POST /transactions` - Accept transaction, calculate publish profile
- `POST /event-processing` - Process event with ordering and duplicate handling
- `POST /replay-jobs` - Create replay job (with authorization)
- `POST /replay-jobs/execute` - Execute a scheduled replay job
- `GET /replay-jobs/executions` - List all replay executions
- `GET /accounts/{accountId}/ordering-state` - Query ordering state

### Technical Stack

- **Runtime:** Python 3.11+, FastAPI, Uvicorn
- **Validation:** Pydantic v2
- **Testing:** pytest, httpx
- **Contracts:** OpenAPI (HTTP), AsyncAPI (Events)
- **Policies:** Cedar, OPA (specification only)

## How to Run

### Prerequisites

- Python 3.11+
- uv (recommended) or pip

### Setup

```bash
# Create virtual environment
uv venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Unix

# Install dependencies
uv pip install -e .
```

### Run Tests

```bash
pytest -v
```

### Run the API Server

```bash
python -m uvicorn apps.api.app.main:app --host 127.0.0.1 --port 8000 --reload
```

### Run Synthetic Scenarios

```bash
python apps/simulator/runner.py synthetic/scenarios/scenario-01-cross-cloud-happy-path.yaml
python apps/simulator/runner.py synthetic/scenarios/scenario-02-outage-replay-recovery.yaml
python apps/simulator/runner.py synthetic/scenarios/scenario-03-out-of-order-event.yaml
python apps/simulator/runner.py synthetic/scenarios/scenario-04-duplicate-event.yaml
```

## How to Test

### Quick Test

```bash
pytest -q
```

### Full Test Suite with Coverage

```bash
pytest -v --tb=short
```

### Test Categories

- **Contract Tests:** Verify OpenAPI and AsyncAPI contracts exist and are valid
- **Unit Tests:** Domain logic for transactions, ordering, duplicates, replay
- **Integration Tests:** API surface validation and scenario fixture presence

## How to Demo

### 1. Start the API

```bash
python -m uvicorn apps.api.app.main:app --host 127.0.0.1 --port 8000
```

### 2. Create a Transaction

```bash
curl -X POST http://127.0.0.1:8000/transactions \
  -H "Content-Type: application/json" \
  -d '{
    "transaction_id": "TX-001",
    "account_id": "ACC-123",
    "amount": 1500.00,
    "currency": "USD",
    "sequence": 1,
    "source_cloud": "onprem",
    "target_domains": ["risk", "analytics"],
    "criticality": "high"
  }'
```

### 3. Check Metrics

```bash
curl http://127.0.0.1:8000/metrics
```

### 4. Create and Execute a Replay Job

```bash
# Create job (requires platform-admin role for critical streams)
curl -X POST http://127.0.0.1:8000/replay-jobs \
  -H "Content-Type: application/json" \
  -d '{
    "stream_name": "finbank.transaction",
    "start_offset": 0,
    "end_offset": 10,
    "reason_code": "incident_recovery",
    "target_domain": "analytics",
    "role": "platform-admin"
  }'

# Execute the job
curl -X POST http://127.0.0.1:8000/replay-jobs/execute \
  -H "Content-Type: application/json" \
  -d '{"job_id": "RPJ-xxxxxxxx"}'
```

## Current Limitations

- **In-Memory Only:** All state (outbox, ordering, duplicates) is in-memory. Data is lost on restart.
- **No Real Broker:** Event transport is simulated, not connected to Kafka/EventBridge/Event Hubs
- **No Persistence:** No database integration (SQL/NoSQL)
- **No Authentication:** No JWT, OAuth, or API key validation
- **Single-Node:** No clustering or distributed execution
- **Basic Authorization:** Simple role check, not full policy engine

## Roadmap

### Near-Term (v1.1)

- [ ] SQLite-based persistence for outbox and ordering state
- [ ] Event retention policy with TTL
- [ ] Basic authentication (API keys)

### Medium-Term (v1.2)

- [ ] Kafka producer/consumer stubs
- [ ] Cross-cloud latency simulation
- [ ] DLQ handling for failed events

### Long-Term (v2.0)

- [ ] Real multi-cloud deployment (AWS/Azure)
- [ ] Full Cedar/OPA policy enforcement
- [ ] Exactly-once semantics
- [ ] Distributed replay workers

## Project Structure

```
.
├── apps/
│   ├── api/           # FastAPI application
│   └── simulator/      # Synthetic scenario runner
├── libs/domain/       # Domain logic (transaction, ordering, duplicate, replay)
├── api/               # OpenAPI contract
├── events/            # AsyncAPI contract
├── decisions/dmn/    # Decision models (transaction profile, replay eligibility)
├── policies/          # Policy specifications (Cedar, OPA)
├── docs/              # Technical specifications (32 documents)
├── synthetic/         # Test scenarios
├── tests/             # Test suite
├── pyproject.toml     # Project configuration
└── README.md          # This file
```

## License

This project is provided as a portfolio demonstration. Use at your own risk in production.

## Credits

Built with focus on enterprise patterns: outbox pattern, event sourcing concepts, multi-cloud governance, and operational observability.
