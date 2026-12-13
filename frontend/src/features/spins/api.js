import { http } from "../../lib/http";

export const getTodaySpin = (spinDate) =>
  http("/spins/today", { params: { spin_date: spinDate } });

export const getTopSpins = () => http("/spins/top");

export const addTodaySpin = ({ collectionItemId, spinDate }) =>
  http("/spins/", {
    method: "POST",
    body: { collection_item_id: collectionItemId, spin_date: spinDate },
  });
