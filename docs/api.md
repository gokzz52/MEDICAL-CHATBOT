# API Documentation

## `POST /api/chat`

Request:

```json
{
  "message": "What are common symptoms of hypertension?",
  "conversation_id": null,
  "language": "en"
}
```

Response includes `answer`, `confidence`, `sources`, `retrieved_chunks`, and `safety_notice`.

## `POST /api/upload-document`

Multipart upload with field name `file`. Supports `.pdf`, `.docx`, and `.txt`.

## `GET /api/history`

Returns conversations and messages.

## `POST /api/feedback`

Request:

```json
{
  "conversation_id": "conversation-id",
  "rating": 5,
  "comment": "Helpful cited answer"
}
```

