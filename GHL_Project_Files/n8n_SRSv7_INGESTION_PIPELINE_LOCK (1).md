# SRSv7 Ingestion Pipeline — PRODUCTION LOCK

**Status:** COMPLETE / LOCKED  
**Date:** 2025-12-18  
**Owner:** Surplus Recovery Specialist (SRS)

## Purpose
Ingest webhook payloads, normalize intake data, upsert contacts in GHL by location, conditionally create opportunities, and respond synchronously to the webhook with execution metadata.

## Canonical Flow (Do Not Modify)
Webhook → Normalize_Intake → GHL_Upsert_Contact_locationId → Extract_ContactId → IF(contactId)
- **true** → GHL_Create_Opportunity → Respond_to_Webhook (200)
- **false** → Respond_to_Webhook (200 with error/null opportunity)

## Nodes (Locked)
1. **srs_v7_intake Webhook**
   - Method: POST
   - Respond: Using Respond to Webhook Node

2. **Normalize_Intake (JS)**
   - Outputs:
     - `locationId`
     - `contact.firstName`
     - `contact.lastName`
     - `contact.email`
     - `contact.phone`
     - `claim.surplusAmount`

3. **GHL_Upsert_Contact_locationId (HTTP)**
   - Method: POST
   - Endpoint: `/contacts/`
   - Auth: Header (Authorization: Bearer <token>)
   - Body (JSON):
```json
{
  "locationId": "{{ $json.locationId }}",
  "firstName": "{{ $json.contact.firstName }}",
  "lastName": "{{ $json.contact.lastName }}",
  "email": "{{ $json.contact.email }}",
  "phone": "{{ $json.contact.phone }}"
}
```

4. **Extract_ContactId (Set)**
   - JSON:
```json
{
  "contactId": "{{ $json.id }}",
  "locationId": "{{ $json.locationId }}"
}
```

5. **IF (contactId exists)**
   - Condition: `{{ !!$json.contactId }}` is true

6. **GHL_Create_Opportunity (HTTP)**
   - Method: POST
   - Endpoint: `/opportunities/`
   - Requires valid `contactId`

7. **Respond_to_Webhook**
   - Response Code: 200
   - Body:
```json
{
  "status": "ok",
  "contactId": "{{ $json.contactId }}",
  "opportunityId": "{{ $json.opportunity?.id || null }}",
  "executionId": "{{ $execution.id }}"
}
```

## Known-Good Notes
- Contact upsert returns `id` (not `contactId`) — extracted explicitly.
- Body mappings must reference normalized fields, not raw webhook body.
- Workflow must be executed from the webhook listener for correct context.
- IF node must gate opportunity creation.

## Change Control
Any changes require:
- New version name
- Fresh execution test
- Explicit approval

— END —
