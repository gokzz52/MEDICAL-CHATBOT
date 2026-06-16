import { MessageSquarePlus, Search, Settings, Stethoscope } from "lucide-react";
import type { ConversationSummary } from "../types/chat";

interface Props {
  conversations: ConversationSummary[];
  onNewChat: () => void;
}

export function Sidebar({ conversations, onNewChat }: Props) {
  return (
    <aside className="hidden w-80 shrink-0 border-r border-slate-200/70 bg-white/80 p-4 backdrop-blur-xl dark:border-white/10 dark:bg-slate-950/70 lg:block">
      <div className="mb-6 flex items-center gap-3">
        <div className="grid size-10 place-items-center rounded-lg bg-medical-500 text-white">
          <Stethoscope size={21} />
        </div>
        <div>
          <h1 className="text-lg font-semibold text-slate-950 dark:text-white">Medical AI</h1>
          <p className="text-xs text-slate-500 dark:text-slate-400">Evidence-first assistant</p>
        </div>
      </div>
      <button
        onClick={onNewChat}
        className="mb-4 flex w-full items-center justify-center gap-2 rounded-lg bg-slate-950 px-4 py-3 text-sm font-medium text-white transition hover:bg-slate-800 dark:bg-white dark:text-slate-950"
      >
        <MessageSquarePlus size={18} /> New Chat
      </button>
      <label className="mb-4 flex items-center gap-2 rounded-lg border border-slate-200 bg-white px-3 py-2 text-sm text-slate-500 dark:border-white/10 dark:bg-white/5">
        <Search size={16} />
        <input className="w-full bg-transparent outline-none" placeholder="Search history" />
      </label>
      <div className="space-y-2">
        {conversations.slice(0, 8).map((conversation) => (
          <button
            key={conversation.id}
            className="w-full rounded-lg px-3 py-3 text-left text-sm text-slate-700 transition hover:bg-slate-100 dark:text-slate-200 dark:hover:bg-white/10"
          >
            <span className="line-clamp-1 font-medium">{conversation.title}</span>
            <span className="text-xs text-slate-400">{new Date(conversation.created_at).toLocaleString()}</span>
          </button>
        ))}
      </div>
      <button className="mt-6 flex items-center gap-2 rounded-lg px-3 py-2 text-sm text-slate-500 hover:bg-slate-100 dark:hover:bg-white/10">
        <Settings size={16} /> Settings
      </button>
    </aside>
  );
}

