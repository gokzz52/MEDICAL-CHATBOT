import { FileUp, Mic, SendHorizontal, Volume2 } from "lucide-react";
import { FormEvent, useRef, useState } from "react";

interface Props {
  loading: boolean;
  onSubmit: (message: string) => void;
  onUpload: (file: File) => void;
}

export function ChatInput({ loading, onSubmit, onUpload }: Props) {
  const [value, setValue] = useState("");
  const fileRef = useRef<HTMLInputElement>(null);

  function handleSubmit(event: FormEvent) {
    event.preventDefault();
    if (!value.trim() || loading) return;
    onSubmit(value.trim());
    setValue("");
  }

  return (
    <form onSubmit={handleSubmit} className="border-t border-slate-200/80 bg-white/90 p-3 backdrop-blur-xl dark:border-white/10 dark:bg-slate-950/80">
      <div className="mx-auto flex max-w-4xl items-end gap-2 rounded-xl border border-slate-200 bg-white p-2 shadow-soft dark:border-white/10 dark:bg-white/10">
        <button type="button" onClick={() => fileRef.current?.click()} title="Upload document" className="grid size-10 shrink-0 place-items-center rounded-lg text-slate-500 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-white/10">
          <FileUp size={20} />
        </button>
        <input
          ref={fileRef}
          type="file"
          accept=".pdf,.docx,.txt"
          className="hidden"
          onChange={(event) => {
            const file = event.target.files?.[0];
            if (file) onUpload(file);
            event.target.value = "";
          }}
        />
        <textarea
          value={value}
          onChange={(event) => setValue(event.target.value)}
          rows={1}
          placeholder="Ask about symptoms, medications, diseases, or a report..."
          className="max-h-32 min-h-10 flex-1 resize-none bg-transparent px-2 py-2 text-sm text-slate-900 outline-none placeholder:text-slate-400 dark:text-white"
        />
        <button type="button" title="Voice input" className="grid size-10 shrink-0 place-items-center rounded-lg text-slate-500 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-white/10">
          <Mic size={20} />
        </button>
        <button type="button" title="Read aloud" className="grid size-10 shrink-0 place-items-center rounded-lg text-slate-500 hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-white/10">
          <Volume2 size={20} />
        </button>
        <button disabled={loading} title="Send" className="grid size-10 shrink-0 place-items-center rounded-lg bg-medical-500 text-white transition hover:bg-medical-600 disabled:opacity-50">
          <SendHorizontal size={20} />
        </button>
      </div>
    </form>
  );
}
