import { useQuery } from "@tanstack/react-query";
import { useInvalidatingMutation } from "../../lib/useInvalidatingMutation";
import * as api from "./api";

export const useTodaySpin = (spinDate) =>
  useQuery({
    queryKey: ["spins", "today", spinDate],
    queryFn: () => api.getTodaySpin(spinDate),
  });

export const useTopSpins = () =>
  useQuery({ queryKey: ["spins", "top"], queryFn: api.getTopSpins });

export const useAddTodaySpin = () =>
  useInvalidatingMutation(api.addTodaySpin, ["spins"]);
