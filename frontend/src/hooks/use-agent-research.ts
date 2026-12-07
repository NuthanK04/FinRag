"use client";

import { useMutation } from "@tanstack/react-query";
import { askAgent } from "@/lib/api/agent";
import { saveResearch } from "@/lib/research-history";

export function useAgentResearch() {
  return useMutation({
    mutationFn: askAgent,
    retry: false,
    onSuccess: (result) => {
      saveResearch(result);
    },
  });
}
