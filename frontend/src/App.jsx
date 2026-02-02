import { useEffect, useState } from "react";
import "./App.css";

const API_BASE = "http://localhost:8000";

async function fetchGames() {
  const response = await fetch(`${API_BASE}/games`);
  if (!response.ok) {
    throw new Error(`Failed to fetch games (status ${response.status})`);
  }
  return await response.json();
}

async function fetchSummary() {
  const response = await fetch(`${API_BASE}/summary`);
  if (!response.ok) {
    throw new Error(`Failed to fetch summary (status ${response.status})`);
  }
  return await response.json();
}

async function refreshFromSteam() {
  const response = await fetch(`${API_BASE}/refresh`, {
    method: "POST",
  });
  if (!response.ok) {
    throw new Error(`Failed to refresh from Steam (status ${response.status})`);
  }
  return await response.json();
}

export default function App() {
  const [games, setGames] = useState([]);
  const [summary, setSummary] = useState(null);

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const [searchQuery, setSearchQuery] = useState("");
  const [sortMode, setSortMode] = useState("name");

  const [isSyncing, setIsSyncing] = useState(false);

  async function loadData() {
    setLoading(true);
    setError(null);

    try {
      const [gamesData, summaryData] = await Promise.all([
        fetchGames(),
        fetchSummary(),
      ]);

      setGames(gamesData);
      setSummary(summaryData);
    } catch (err) {
      console.error(err);
      setError(`Failed to load library: ${err.message}`);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadData();
  }, []);

  async function handleRefresh() {
    setIsSyncing(true);
    setError(null);

    try {
      await refreshFromSteam();
      await loadData();
    } catch (err) {
      console.error(err);
      setError(`Failed to refresh from Steam: ${err.message}`);
    } finally {
      setIsSyncing(false);
    }
  }

  function handleSearchChange(newValue) {
    setSearchQuery(newValue);
  }

  function handleSortChange(newMode) {
    setSortMode(newMode);
  }

  let filteredGames = games;
  const trimmedQuery = searchQuery.trim().toLowerCase();
  if (trimmedQuery.length > 0) {
    filteredGames = games.filter((game) =>
      game.name.toLowerCase().includes(trimmedQuery)
    );
  }

  const sortedGames = [...filteredGames];

  if (sortMode === "name") {
    sortedGames.sort((a, b) =>
      a.name.toLowerCase().localeCompare(b.name.toLowerCase())
    );
  } else if (sortMode === "playtime") {
    const getPlaytimeMinutes = (g) =>
      g.playtime_minutes !== undefined ? g.playtime_minutes : g.playtime;

    sortedGames.sort(
      (a, b) => getPlaytimeMinutes(b) - getPlaytimeMinutes(a)
    );
  }

  if (loading) {
    return (
      <div className="app app--center">
        <p className="app__status">Loading your Steam library...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="app app--center">
        <div className="app__error">
          <p>{error}</p>
          <button onClick={loadData} className="button button--primary">
            Retry
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="app">
      <Header
        summary={summary}
        onRefresh={handleRefresh}
        isSyncing={isSyncing}
      />

      <FiltersBar
        searchQuery={searchQuery}
        onSearchChange={handleSearchChange}
        sortMode={sortMode}
        onSortChange={handleSortChange}
      />

      <GameGrid games={sortedGames} />
    </div>
  );
}

function Header({ summary, onRefresh, isSyncing }) {
  const gameCount = summary?.game_count ?? 0;
  const totalHours = summary?.total_hours ?? 0;

  return (
    <header className="header">
      <div>
        <h1 className="header__title">Steam Library</h1>
        <p className="header__subtitle">
          {gameCount} games · {totalHours.toFixed(1)} total hours
        </p>
      </div>

      <button
        className="button button--primary"
        onClick={onRefresh}
        disabled={isSyncing}
      >
        {isSyncing ? "Syncing…" : "Refresh from Steam"}
      </button>
    </header>
  );
}

function FiltersBar({ searchQuery, onSearchChange, sortMode, onSortChange }) {
  return (
    <section className="filters">
      <input
        type="text"
        className="filters__search"
        placeholder="Search games…"
        value={searchQuery}
        onChange={(e) => onSearchChange(e.target.value)}
      />

      <select
        className="filters__sort"
        value={sortMode}
        onChange={(e) => onSortChange(e.target.value)}
      >
        <option value="name">Name (A → Z)</option>
        <option value="playtime">Playtime (high → low)</option>
      </select>
    </section>
  );
}

function GameGrid({ games }) {
  if (!games || games.length === 0) {
    return (
      <main className="grid grid--empty">
        <p>No games to display. Try refreshing or changing your filters.</p>
      </main>
    );
  }

  return (
    <main className="grid">
      {games.map((game) => (
        <GameCard key={game.appid} game={game} />
      ))}
    </main>
  );
}

function GameCard({ game }) {
  const playtimeMinutes =
    game.playtime_minutes !== undefined ? game.playtime_minutes : game.playtime;
  const playtimeHours = playtimeMinutes / 60;

  return (
    <article className="card">
      {game.image_url && (
        <img
          className="card__image"
          src={game.image_url}
          alt={game.name}
          loading="lazy"
        />
      )}

      <div className="card__body">
        <h3 className="card__title">{game.name}</h3>
        <p className="card__meta">{playtimeHours.toFixed(1)} hours played</p>
      </div>
    </article>
  );
}
