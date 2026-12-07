"use client";

import { useQuery } from "@tanstack/react-query";
import { developerApi } from "@/lib/api/developer";

export function useDeveloperStatus() {
  const backend = useQuery({
    queryKey: ["developer", "backend"],
    queryFn: developerApi.backend,
    refetchInterval: 30000,
    retry: false,
  });

  const agent = useQuery({
    queryKey: ["developer", "agent"],
    queryFn: developerApi.agent,
    refetchInterval: 30000,
    retry: false,
  });

  const financial = useQuery({
    queryKey: ["developer", "financial"],
    queryFn: developerApi.financial,
    refetchInterval: 30000,
    retry: false,
  });

  const capabilities = useQuery({
    queryKey: ["developer", "capabilities"],
    queryFn: developerApi.capabilities,
    staleTime: 300000,
    retry: false,
  });

  const documents = useQuery({
    queryKey: ["developer", "documents"],
    queryFn: developerApi.documents,
    staleTime: 300000,
    retry: false,
  });

  function refreshAll() {
    return Promise.all([
      backend.refetch(),
      agent.refetch(),
      financial.refetch(),
      capabilities.refetch(),
      documents.refetch(),
    ]);
  }

  return {
    backend,
    agent,
    financial,
    capabilities,
    documents,
    refreshAll,
  };
}
