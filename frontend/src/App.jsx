import { Navigate, Route, Routes } from "react-router-dom";
import Layout from "./components/Layout";
import HomePage from "./features/home/HomePage";
import CollectionPage from "./features/collection/CollectionPage";
import WishlistPage from "./features/wishlist/WishlistPage";
import SpinsPage from "./features/spins/SpinsPage";
import SearchPage from "./features/discogs/SearchPage";
import ReleasePage from "./features/discogs/ReleasePage";

export default function App() {
  return (
    <Routes>
      <Route element={<Layout />}>
        <Route index element={<HomePage />} />
        <Route path="collection" element={<CollectionPage />} />
        <Route path="wishlist" element={<WishlistPage />} />
        <Route path="spins" element={<SpinsPage />} />
        <Route path="search" element={<SearchPage />} />
        <Route path="releases/:releaseId" element={<ReleasePage />} />
        <Route path="*" element={<Navigate to="/collection" replace />} />
      </Route>
    </Routes>
  );
}
