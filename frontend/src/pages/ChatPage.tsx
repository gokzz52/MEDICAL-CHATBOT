import { Activity, Moon, ShieldAlert, Sun } from "lucide-react";
import { useState } from "react";
import { ChatInput } from "../components/ChatInput";
import { MessageBubble } from "../components/MessageBubble";
import { Sidebar } from "../components/Sidebar";
import { SourcePanel } from "../components/SourcePanel";
import { useChat } from "../hooks/useChat";

export function ChatPage() {
  const { messages, submit, newChat, history, chatMutation, uploadMutation, latestSources } = useChat();
  const [dark, setDark] = useState(true);

  return (
    <div className={dark ? "dark" : ""}>
      <main className="relative flex h-screen overflow-hidden bg-slate-100 text-slate-950 dark:bg-slate-950 dark:text-white">
        <div className="pointer-events-none absolute inset-0 bg-[linear-gradient(135deg,rgba(14,165,198,0.12),transparent_32%),linear-gradient(225deg,rgba(16,185,129,0.08),transparent_38%)]" />
        <Sidebar conversations={history.data ?? []} onNewChat={newChat} />
        <section className="relative flex min-w-0 flex-1 flex-col">
          <header className="flex items-center justify-between border-b border-slate-200/70 bg-white/70 px-4 py-3 backdrop-blur-xl dark:border-white/10 dark:bg-slate-950/70">
            <div className="flex items-center gap-3">
              <div className="grid size-10 place-items-center rounded-lg bg-emerald-500/15 text-emerald-600 dark:text-emerald-300">
                <Activity size={20} />
              </div>
              <div>
                <h2 className="font-semibold">Clinical RAG Console</h2>
                <p className="text-xs text-slate-500 dark:text-slate-400">Context-grounded responses with medical safety checks</p>
              </div>
            </div>
            <button onClick={() => setDark((value) => !value)} title="Toggle theme" className="grid size-10 place-items-center rounded-lg border border-slate-200 bg-white text-slate-600 dark:border-white/10 dark:bg-white/10 dark:text-slate-200">
              {dark ? <Sun size={18} /> : <Moon size={18} />}
            </button>
          </header>
          <div className="flex-1 overflow-y-auto px-4 py-6">
            <div className="mx-auto flex max-w-4xl flex-col gap-4">
              {messages.length === 0 && (
                <div className="rounded-xl border border-slate-200 bg-white/90 p-5 shadow-soft dark:border-white/10 dark:bg-white/10">
                  <div className="mb-3 flex items-center gap-2 text-sm font-semibold text-amber-700 dark:text-amber-200">
                    <ShieldAlert size={18} /> Medical Safety Notice
                  </div>
                  <p className="text-sm leading-6 text-slate-600 dark:text-slate-300">
                    I am an AI assistant and not a licensed medical professional. Upload trusted medical documents, then ask a question to receive cited, retrieval-grounded answers.
                  </p>
                </div>
              )}
              {messages.map((message) => (
                <MessageBubble key={message.id} message={message} />
              ))}
              {chatMutation.isPending && (
                <div className="w-fit rounded-xl border border-slate-200 bg-white px-4 py-3 text-sm text-slate-500 dark:border-white/10 dark:bg-white/10 dark:text-slate-300">
                  Reviewing retrieved context...
                </div>
              )}
              {uploadMutation.isPending && <p className="text-sm text-medical-600 dark:text-cyan-200">Indexing document...</p>}
            </div>
          </div>
          <ChatInput loading={chatMutation.isPending} onSubmit={submit} onUpload={(file) => uploadMutation.mutate(file)} />
        </section>
        <SourcePanel sources={latestSources} />
      </main>
    </div>
  );
}
