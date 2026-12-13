import { NavLink, Outlet } from "react-router-dom";

const NAV = [
  { to: "/collection", label: "My Collection" },
  { to: "/spins", label: "My Spins" },
  { to: "/wishlist", label: "Wishlist" },
  { to: "/search", label: "Search for Records" },
];

export default function Layout() {
  return (
    <>
      <header className="topbar">
        <div className="container topbar__inner">
          <NavLink to="/" className="wordmark">Sunday Spins</NavLink>
          <nav className="nav" aria-label="Main">
            {NAV.map(({ to, label }) => <NavLink key={to} to={to}>{label}</NavLink>)}
          </nav>
        </div>
      </header>
      <main className="container">
        <Outlet />
      </main>
    </>
  );
}
