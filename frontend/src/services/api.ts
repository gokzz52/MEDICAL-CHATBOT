import type { ChatResponse, ConversationSummary } from "../types/chat";

const API_BASE = import.meta.env.VITE_API_BASE ?? "http://localhost:8000/api";

export async function sendChat(message: string, conversationId?: string): Promise<ChatResponse> {
  const response = await fetch(`${API_BASE}/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message, conversation_id: conversationId })
  });
  if (!response.ok) throw new Error(await readError(response, "Unable to send message"));
  return response.json();
}

export async function getHistory(): Promise<ConversationSummary[]> {
  const response = await fetch(`${API_BASE}/history`);
  if (!response.ok) throw new Error(await readError(response, "Unable to load history"));
  return response.json();
}

export interface UploadResponse {
  document_id: string;
  filename: string;
  chunks: number;
  status: string;
}

export async function uploadDocument(file: File): Promise<UploadResponse> {
  const form = new FormData();
  form.append("file", file);
  const response = await fetch(`${API_BASE}/upload-document`, { method: "POST", body: form });
  if (!response.ok) throw new Error(await readError(response, "Unable to upload document"));
  return response.json();
}

async function readError(response: Response, fallback: string) {
  try {
    const data = await response.json();
    return data.detail ?? fallback;
  } catch {
    return fallback;
  }
}
