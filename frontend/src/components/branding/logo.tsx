import Image from "next/image";

export function Logo() {
  return (
    <div className="flex items-center gap-3">
      <Image
        src="/finrag-logo.svg"
        alt="FinRAG logo"
        width={40}
        height={40}
        priority
      />
      <div>
        <h1 className="text-xl font-semibold tracking-tight">
          FinRAG
        </h1>
        <p className="text-xs text-muted-foreground">
          Financial Intelligence
        </p>
      </div>
    </div>
  );
}
