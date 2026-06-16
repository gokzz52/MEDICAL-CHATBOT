import ReactMarkdown from "react-markdown";
import { motion } from "framer-motion";
import { ShieldCheck } from "lucide-react";
import type { ChatMessage } from "../types/chat";

export function MessageBubble({ message }: { message: ChatMessage }) {
  const isUser = message.role === "user";
  return (
    <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className={`flex ${isUser ? "justify-end" : "justify-start"}`}>
      <div className={`max-w-[88%] rounded-xl px-4 py-3 shadow-sm md:max-w-[74%] ${isUser ? "bg-medical-600 text-white" : "border border-slate-200 bg-white text-slate-800 dark:border-white/10 dark:bg-white/10 dark:text-slate-100"}`}>
        <ReactMarkdown className="prose prose-sm max-w-none dark:prose-invert">{message.content}</ReactMarkdown>
        <div className={`mt-3 flex items-center gap-2 text-xs ${isUser ? "text-cyan-50" : "text-slate-500 dark:text-slate-400"}`}>
          {!isUser && <ShieldCheck size={14} />}
          {new Date(message.timestamp).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
          {message.confidence !== undefined && <span>Confidence {Math.round(message.confidence * 100)}%</span>}
        </div>
      </div>
    </motion.div>
  );
}
