import { useMutation, useQuery } from "@tanstack/react-query";
import { useMemo, useState } from "react";
import { getHistory, sendChat, uploadDocument } from "../services/api";
import type { ChatMessage } from "../types/chat";

export function useChat() {
  const [conversationId, setConversationId] = useState<string | undefined>();
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const history = useQuery({ queryKey: ["history"], queryFn: getHistory });

  const chatMutation = useMutation({
    mutationFn: (message: string) => sendChat(message, conversationId),
    onSuccess: (data) => {
      setConversationId(data.conversation_id);
      setMessages((items) => [
        ...items,
        {
          id: crypto.randomUUID(),
          role: "assistant",
          content: data.answer,
          timestamp: data.timestamp,
          confidence: data.confidence,
          sources: data.sources
        }
      ]);
    }
  });

  const uploadMutation = useMutation({
    mutationFn: uploadDocument,
    onSuccess: (data) => {
      setMessages((items) => [
        ...items,
        {
          id: crypto.randomUUID(),
          role: "assistant",
          content: `Document uploaded and indexed: **${data.filename}**. Created ${data.chunks} searchable chunks. You can ask questions from this file now.`,
          timestamp: new Date().toISOString(),
          confidence: 1,
          sources: []
        }
      ]);
    },
    onError: (error) => {
      setMessages((items) => [
        ...items,
        {
          id: crypto.randomUUID(),
          role: "assistant",
          content: `Upload failed: ${error instanceof Error ? error.message : "Unknown error"}`,
          timestamp: new Date().toISOString(),
          confidence: 0,
          sources: []
        }
      ]);
    }
  });

  function submit(message: string) {
    const timestamp = new Date().toISOString();
    setMessages((items) => [...items, { id: crypto.randomUUID(), role: "user", content: message, timestamp }]);
    chatMutation.mutate(message);
  }

  function newChat() {
    setConversationId(undefined);
    setMessages([]);
  }

  const latestSources = useMemo(() => messages.flatMap((message) => message.sources ?? []).slice(-5), [messages]);

  return { messages, submit, newChat, history, chatMutation, uploadMutation, latestSources };
}
