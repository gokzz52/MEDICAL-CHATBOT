export type Role = "user" | "assistant";

export interface SourceChunk {
  source: string;
  text: string;
  score: number;
}

export interface ChatMessage {
  id: string;
  role: Role;
  content: string;
  timestamp: string;
  confidence?: number;
  sources?: SourceChunk[];
}

export interface ChatResponse {
  conversation_id: string;
  answer: string;
  confidence: number;
  sources: SourceChunk[];
  retrieved_chunks: SourceChunk[];
  safety_notice: string;
  timestamp: string;
}

export interface ConversationSummary {
  id: string;
  title: string;
  created_at: string;
  messages: ChatMessage[];
}

