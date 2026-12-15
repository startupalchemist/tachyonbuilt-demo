# Solution brief

## Business scenario

A contractor reviews change orders against available budget and approval status.

## Workflow

Change request → budget validation → approval queue → decision

## Acceptance criteria

- The evaluation endpoint accepts a JSON request and returns a decision or calculated result.
- Invalid input returns HTTP 400.
- Business logic is isolated in app.py and covered by unit tests.

## Local API demonstration

Run `python3 server.py`, then in another terminal run

```bash
curl -X POST http://127.0.0.1:8080/evaluate -H 'Content-Type: application/json' -d '{"order":{"cost":1200,"approved":false},"remaining_budget":5000}'
```

## Delivery considerations

This local demonstration has no authentication or persistent storage. Production implementation would require access controls, audit logging, integration tests and stakeholder acceptance.
