import { FileText } from "lucide-react";
import type { SourceChunk } from "../types/chat";

export function SourcePanel({ sources }: { sources: SourceChunk[] }) {
  return (
    <section className="hidden w-96 shrink-0 border-l border-slate-200/70 bg-white/70 p-4 backdrop-blur-xl dark:border-white/10 dark:bg-slate-950/60 xl:block">
      <h2 className="mb-4 text-sm font-semibold uppercase text-slate-500 dark:text-slate-400">Retrieved Chunks</h2>
      <div className="space-y-3">
        {sources.length === 0 && <p className="rounded-lg border border-dashed border-slate-300 p-4 text-sm text-slate-500 dark:border-white/15">No sources yet.</p>}
        {sources.map((source, index) => (
          <article key={`${source.source}-${index}`} className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm dark:border-white/10 dark:bg-white/10">
            <div className="mb-2 flex items-center justify-between gap-3">
              <div className="flex min-w-0 items-center gap-2 text-sm font-medium text-slate-800 dark:text-white">
                <FileText size={16} className="shrink-0 text-medical-500" />
                <span className="truncate">{source.source}</span>
              </div>
              <span className="rounded-md bg-emerald-50 px-2 py-1 text-xs text-emerald-700 dark:bg-emerald-500/15 dark:text-emerald-200">
                {Math.round(source.score * 100)}%
              </span>
            </div>
            <p className="line-clamp-5 text-sm leading-6 text-slate-600 dark:text-slate-300">{source.text}</p>
          </article>
        ))}
      </div>
    </section>
  );
}
