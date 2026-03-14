# Resilient Workflow Decision Platform
## Loan Approval Workflow System

## Project Overview

This project is a **workflow decision system** that automates a simple loan approval process.

The system receives a request, runs several verification steps, applies business rules, and then returns a decision such as **approve, reject, or manual review**.

The goal of this project is to demonstrate how a **resilient workflow platform** can handle real-world business processes while supporting:

- rule-based decision making
- workflow state tracking
- audit logging
- retry mechanisms for failures
- duplicate request handling

Although the example used in this project is a **loan approval workflow**, the platform is designed so that **other workflows can be added easily** in the future.

---

# System Workflow

When a loan request is sent to the system, it goes through several stages.

## Step 1 — Request Intake

A user sends a request to start a workflow through an API.

The request includes:

- a unique request ID
- the workflow type
- input data (such as credit score)

Example request:

POST /workflow/start

```json
{
  "request_id": "loan123",
  "workflow_type": "loan_approval",
  "data": {
    "credit_score": 720
  }
}
```

---

## Step 2 — KYC Verification

The system performs a **KYC (Know Your Customer) verification**.

This step represents identity verification used in real banking systems.

In this project, the KYC service is simulated.

If the KYC service fails, the system automatically retries the operation.

---

## Step 3 — Credit Check

After KYC verification, the system performs a credit check using a simulated credit service.

This represents communication with a **credit bureau** in real financial systems.

If the credit service fails, the system retries the operation before marking the workflow as failed.

---

## Step 4 — Rule Evaluation

Once the verification steps are complete, the system evaluates business rules.

The loan approval decision is based on the customer's credit score.

| Credit Score | Decision |
|--------------|----------|
| 700 or higher | Approve |
| 600 – 699 | Manual Review |
| Below 600 | Reject |

---

## Step 5 — Final Decision

After rule evaluation, the system returns the final result.

Example response:

```json
{
  "result": "approve"
}
```

Possible results:

- approve
- manual_review
- reject

---

# Key Features

## Workflow Engine

The workflow engine controls the execution of workflow steps and ensures they run in the correct order.

---

## Rule Engine

The rule engine contains the business logic that determines the final decision.

Rules can easily be modified or extended for additional workflows.

---

## State Management

Each workflow request has a state that tracks its progress.

Possible states:

- RECEIVED
- COMPLETED
- FAILED

This allows the system to monitor workflow progress.

---

## Audit Logging

Every step executed in the workflow is recorded in the audit logs.

Example log sequence:

- request_received
- kyc_check_started
- credit_check_completed
- decision_made

Audit logs allow the system to explain **how a decision was made**.

---

## Idempotency (Duplicate Request Handling)

The system prevents duplicate processing.

If the same `request_id` is sent again, the system returns the previously stored result instead of processing the workflow again.

Example duplicate response:

```json
{
  "status": "duplicate",
  "result": "approve"
}
```

---

## Retry Mechanism

External services may fail in real-world systems.

To handle this, the system retries failed operations.

Example scenario:

credit_service failure  
→ retry attempt  
→ retry attempt  
→ retry attempt  
→ workflow failure

---

## External Service Simulation

Two external services are simulated:

- KYC verification service
- Credit scoring service

These services sometimes fail randomly to test system resilience.

---

# API Endpoints

## Start Workflow

```
POST /workflow/start
```

Starts a workflow process.

Example request:

```json
{
  "request_id": "loan123",
  "workflow_type": "loan_approval",
  "data": {
    "credit_score": 720
  }
}
```

Example response:

```json
{
  "result": "approve"
}
```

---

## Get Workflow Status

```
GET /workflow/status/{request_id}
```

Returns the current workflow state and decision.

Example response:

```json
{
  "request_id": "loan123",
  "workflow": "loan_approval",
  "state": "COMPLETED",
  "result": "approve"
}
```

---

## Get Audit Logs

```
GET /workflow/audit/{request_id}
```

Returns the list of workflow steps executed for the request.

---

# Project Structure

```
decision_system/

app/
 ├── api/            # API endpoints
 ├── engine/         # workflow engine and rule engine
 ├── services/       # state manager and audit logger
 ├── external/       # simulated external services
 ├── database.py     # database configuration
 ├── models.py       # database models
 └── main.py         # application entry point

tests/               # automated tests

requirements.txt
README.md
```

---

# Running the Project

## Install Dependencies

```
pip install -r requirements.txt
```

---

## Start the Server

```
uvicorn app.main:app --reload
```

The server will run at:

```
http://127.0.0.1:8000
```

---

# Running Tests

Run automated tests using:

```
pytest -v
```

The tests verify:

- loan approval logic
- manual review cases
- rejection cases
- dependency failures
- retry behavior
- duplicate request handling
- audit log creation

---

# Future Improvements

Possible improvements include:

- supporting multiple workflow types
- storing rules in configuration files
- adding a monitoring dashboard
- integrating real external services
- scaling the system for distributed execution

---

# Conclusion

This project demonstrates a **resilient workflow decision platform** capable of automating business decisions.

The loan approval workflow is used as an example to show how the platform processes requests, handles failures, and produces reliable decisions.

The architecture is flexible and can be extended to support other business workflows in the future.