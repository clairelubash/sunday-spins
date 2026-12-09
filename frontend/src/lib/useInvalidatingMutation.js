import { useMutation, useQueryClient } from "@tanstack/react-query";

/** Mutation that refetches the given query keys on success. */
export function useInvalidatingMutation(mutationFn, keys) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn,
    onSuccess: () => keys.forEach((key) => queryClient.invalidateQueries({ queryKey: [key] })),
  });
}
